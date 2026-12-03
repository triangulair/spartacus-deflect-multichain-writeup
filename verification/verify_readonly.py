#!/usr/bin/env python3
"""Standalone read-only JSON-RPC verifier for public incident ledgers (stdlib only).

Defaults to --dry-run (zero network traffic). Pass --live to query whitelisted
public RPC endpoints for rows with an explicit rpc_method.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ALLOWED_RPCS: dict[str, str] = {
    "ethereum": "https://ethereum-rpc.publicnode.com",
    "fantom": "https://rpcapi.fantom.network",
    "arbitrum": "https://arbitrum-one-rpc.publicnode.com",
    "optimism": "https://optimism-rpc.publicnode.com",
    "base": "https://base-rpc.publicnode.com",
    "avalanche": "https://avalanche-c-chain-rpc.publicnode.com",
    "bsc": "https://bsc-rpc.publicnode.com",
}

ERC20_TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"


def _pad_address(addr: str) -> str:
    clean = addr.lower().removeprefix("0x")
    if len(clean) != 40 or any(c not in "0123456789abcdef" for c in clean):
        raise ValueError(f"Invalid EVM address: {addr}")
    return clean.rjust(64, "0")


def build_rpc_request(row: dict[str, str], req_id: int) -> tuple[str, dict[str, Any]] | None:
    visibility = row.get("visibility", "public").strip().lower()
    if visibility and visibility != "public":
        return None
    method = row.get("rpc_method", "").strip()
    if not method:
        return None
    chain = row.get("chain", "").strip().lower()
    endpoint = ALLOWED_RPCS.get(chain)
    if not endpoint:
        raise ValueError(f"Chain not in whitelisted public RPCs: {row.get('chain')}")
    target = row.get("address_or_hash", "").strip()

    if method == "tx_receipt":
        payload = {"jsonrpc": "2.0", "id": req_id, "method": "eth_getTransactionReceipt", "params": [target]}
    elif method.startswith("erc20_balance:"):
        token_addr = method.split(":", 1)[1].strip()
        call_data = "0x70a08231" + _pad_address(target)
        payload = {"jsonrpc": "2.0", "id": req_id, "method": "eth_call", "params": [{"to": token_addr, "data": call_data}, "latest"]}
    elif method == "erc20_total_supply":
        payload = {"jsonrpc": "2.0", "id": req_id, "method": "eth_call", "params": [{"to": target, "data": "0x18160ddd"}, "latest"]}
    elif method == "univ2_reserves":
        payload = {"jsonrpc": "2.0", "id": req_id, "method": "eth_call", "params": [{"to": target, "data": "0x0902f1ac"}, "latest"]}
    else:
        raise ValueError(f"Unsupported rpc_method: {method}")
    return endpoint, payload


def post_json_rpc(endpoint: str, payload: dict[str, Any], timeout: int = 10) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(endpoint, data=data, headers={"Content-Type": "application/json", "User-Agent": "incident-verify-ro/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def summarize_result(method: str, result: Any) -> str:
    if result is None:
        return "null (not found)"
    if method == "tx_receipt" and isinstance(result, dict):
        blk = int(result.get("blockNumber", "0x0"), 16)
        status = result.get("status", "unknown")
        logs = result.get("logs", [])
        transfers = sum(1 for lg in logs if lg.get("topics") and lg["topics"][0].lower() == ERC20_TRANSFER_TOPIC)
        return f"block={blk}, status={status}, erc20_transfers={transfers}"
    if method.startswith("erc20_balance:") or method == "erc20_total_supply":
        raw_int = int(str(result), 16)
        return f"raw_uint256={raw_int} (18dec={raw_int / 1e18:,.4f})"
    if method == "univ2_reserves" and isinstance(result, str) and len(result) >= 130:
        clean = result.removeprefix("0x")
        r0 = int(clean[0:64], 16)
        r1 = int(clean[64:128], 16)
        return f"reserve0={r0}, reserve1={r1}"
    return str(result)[:120]


def main() -> int:
    ap = argparse.ArgumentParser(description="Read-only JSON-RPC verifier for incident ledgers")
    ap.add_argument("--ledger", required=True, help="Path to ledger CSV (entities_ledger.csv or ledger_checks.csv)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Print planned JSON-RPC calls without network traffic (default)")
    mode.add_argument("--live", action="store_true", help="Execute live read-only JSON-RPC calls against whitelisted hosts")
    args = ap.parse_args()

    ledger_path = Path(args.ledger).expanduser()
    if not ledger_path.is_file():
        print(f"ERROR: ledger file not found: {ledger_path}", file=sys.stderr)
        return 1

    with ledger_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    planned: list[tuple[dict[str, str], str, dict[str, Any]]] = []
    for idx, row in enumerate(rows, 1):
        try:
            built = build_rpc_request(row, idx)
        except ValueError as exc:
            print(f"ERROR [{row.get('id', idx)}]: {exc}", file=sys.stderr)
            return 1
        if built is not None:
            planned.append((row, built[0], built[1]))

    mode_label = "LIVE" if args.live else "DRY-RUN (no network traffic)"
    print(f"Mode: {mode_label} | Ledger: {ledger_path} | Queries: {len(planned)}")
    if not planned:
        print("No verifiable public rows with rpc_method found.")
        return 0

    failures = 0
    for row, endpoint, payload in planned:
        row_id = row.get("id", "?")
        chain = row.get("chain", "?")
        rpc_method = row.get("rpc_method", "")
        target = row.get("address_or_hash", "")
        if not args.live:
            print(f"  [{row_id}] {chain} -> {endpoint} | {payload['method']} ({rpc_method}) | target={target}")
            continue
        try:
            resp = post_json_rpc(endpoint, payload)
            if "error" in resp:
                print(f"  FAIL [{row_id}] {chain} ({rpc_method}): {resp['error']}")
                failures += 1
            else:
                print(f"  OK   [{row_id}] {chain} ({rpc_method}): {summarize_result(rpc_method, resp.get('result'))}")
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            print(f"  FAIL [{row_id}] {chain} ({rpc_method}): {exc}")
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
