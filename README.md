# On-chain treasury incident follow-up: Spartacus Deflect and the Multichain bridge crisis (2022 to 2023)

Read-only public ledger reconstruction of treasury movements, off-UI Multichain DAI liquidity, governance visibility gaps, and asset-preservation constraints across Fantom and Ethereum.

<!-- BEGIN:META -->
| Field | Value |
| :--- | :--- |
| Case ID | `2023-05-spartacus-multichain` |
| Incident window | 2022-08-03 to 2023-11-09 |
| Status | Closed |
| Chains | Fantom, Ethereum |
| Active modules | governance-bridge, tracing |
| Updated | 2026-12-03 |
<!-- END:META -->

Maintained as part of the public defensive analysis portfolio at `tokenoverflow.xyz`. See [**incident-log.md**](incident-log.md) for the UTC timeline and full public ledger, [**index.html**](index.html) for the standalone report view, and [**verification/verify_readonly.py**](verification/verify_readonly.py) for reproducible read-only JSON-RPC checks.

## Scope and disclosure boundary

Strictly descriptive read-only analysis built on public EVM ledger records and archived community treasury reviews from 2022 to 2023. Personal wallets, private messages, handles, collective legal fee transfers, and attribution to natural persons are excluded.

## Executive summary

Between August 2022 and August 2023, token holders monitoring Spartacus on Fantom faced two overlapping failures: opaque treasury custody under an advertised 3-of-5 multisig with undocumented signer independence, followed by cross-chain liquidity disruption when the Multichain bridge stalled in May 2023. Earlier governance tracking had already recorded parallel Snapshot proposals on `spacommunity.eth` and cited a Fantom `USDC` transfer of `5,042,918.28 USDC` settled on December 5, 2021 at block `24055657` (`0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b`), with developer wallet attribution tracked strictly as an archived community claim.

During the June 2023 bridge disruption, public front-end dashboards reported stale liquidity figures. Reading raw Ethereum transactions and the canonical `DAI` contract (`0x6b175474e89094c44da98b954eedeac495271d0f`) confirmed four bridge settlements between `09:24:23` and `09:37:35 UTC` on June 4, 2023 totaling `2,397,600 DAI` net (`2.4M DAI` gross less `0.1%` bridge fees). Archived community checks on the same day reported `22M DAI` on Ethereum custody address `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe` omitted by the Multichain web UI (a live `latest` balance check on `2026-12-03` shows `650.95 DAI` remaining, while historical block state requires an archive node). On June 7, 2023, on-chain monitoring confirmed a `6,000,000 DAI` transfer on Fantom (`04:44:43 UTC`, block `63705283`), alongside a separate archived community estimate of `1.4M USD` plus `500K USD` in `FTM` still exposed on Fantom.

## Governance, treasury, and bridge visibility

Public interfaces concealed both undocumented signer independence and residual cross-chain backing. Comparing claimed governance and front-end views against raw contract state reveals the exact blind spots observed during the incident.

```mermaid
flowchart LR
  subgraph Claimed["Public interface and claimed controls"]
    C1["Advertised DAO governance and 3-of-5 treasury multisig"]
    C2["Multichain web UI showing depleted DAI bridge liquidity"]
    C3["Token balances grouped by ticker symbol across chains"]
  end
  subgraph Actual["Observed ledger state and constraints"]
    A1["Five multisig addresses without documented signer independence and unexecuted spacommunity.eth votes"]
    A2["22M DAI reported via direct contract check on 0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe on 2023-06-04 (archived; 650.95 DAI left at latest)"]
    A3["Issuer-freezable USDC vs contract-immutable DAI under legal orders"]
  end
```

### Off-UI liquidity and contract reconciliation

1. Use multi-chain indexers (`DeBank`) strictly as discovery leads (`indexed_lead`), then verify every movement against raw `Transfer` and `Internal Transactions` logs on `Etherscan` and `FtmScan`.
2. Inspect verified Solidity source and call `Read Contract` (`balanceOf`, `totalSupply`, `getReserves`, `token0`, `token1`) to confirm exact holdings omitted by hosted front-ends.
3. Assess constant-product AMM contagion risk (`x * y = k`) whenever healthy reserves remain paired with bridge-impaired wrapped assets, because arbitrageurs selling devalued bridged tokens drain the healthy side until governance withdraws the position.

### Freezeability and legal preservation boundaries

Documenting disputed treasuries requires separating custody mechanics from enforcement limits. Centrally issued stablecoins (`USDC`) can be frozen at a targeted wallet address by Circle pursuant to a court order, whereas decentralized stablecoins (`DAI`) cannot be frozen at the token contract level. Anchoring every timeline event to immutable transaction hashes preserves verifiable records without relying on volatile front-end screenshots.

## Cross-chain investigation milestones

The sequence below summarizes chronological investigation checkpoints across Fantom and Ethereum rather than a single continuous transfer path of the same token batch.

```mermaid
flowchart LR
  M1["Milestone 1 (2021-12-05 / Aug 2022): 5,042,918.28 Fantom USDC tx verified; LBP attribution archived"] --> M2["Milestone 2 (2023-06-04 09:24 to 09:37 UTC): four Ethereum DAI bridge settlements totaling 2,397,600 DAI net"]
  M2 --> M3["Milestone 3 (2023-06-04 09:41 UTC archive): 22M DAI reported off-UI on 0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe"]
  M3 --> M4["Milestone 4 (Jun to Aug 2023 follow-up): 6M Fantom DAI tx (06-07) and 500K Ethereum DAI tx (08-07) verified"]
```

1. On June 4, 2023 between `09:24:23` and `09:37:35 UTC` (blocks `17406340`, `17406356`, `17406380`, and `17406406`), four Ethereum transactions (`0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b`, `0x455752d64c65139d8d37441f915ada2a21597444e8f8f958f097a2caa9ce582e`, `0x9ed4233edd53e0e063a5847eb592da8b39f0c1b8c83d18b5d016249cb205b527`, and `0x648d20b934c49d1e9308ebeb4847ea189eafd946a7b2e7e84e52c26d1f24700f`) settled `99,900`, `799,200`, `799,200`, and `699,300 DAI` net (`2,397,600 DAI` net after `0.1%` Multichain bridge fees on `2.4M DAI` gross), relayed live in community channels between `09:30` and `09:37 UTC`.
2. Direct contract inspection logged on June 4, 2023 at `09:41 UTC` reported `22M DAI` on `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe` when the hosted bridge UI appeared dry; this historical figure stays classified as `Observed archive` because free public RPC nodes reject historical `eth_call` queries (`HTTP 403`), whereas a live `latest` read on `2026-12-03` proves `650.95 DAI` remaining.
3. Subsequent tracking verified `0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a` (`6,000,000` Fantom `DAI` at `04:44:43 UTC`, block `63705283` on June 7, 2023) and `0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a` (`500,000` Ethereum `DAI` at `10:30:23 UTC`, block `17862471` on August 7, 2023), while bridged Fantom `USDC` depegged below `0.10 USD` in mid-July.

## Evidence classification and key contracts

<!-- BEGIN:LEDGER_SUMMARY -->
| ID | Chain | Role | Identifier | Amount / asset | Evidence tier |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `E01` | Fantom | Fantom USDC transfer on 2021-12-05 (cited in Aug 2022 LBP dispute; wallet attribution archived) | `0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b` | 5042918.28 USDC (Fantom) | Proven on-chain |
| `E02` | Fantom | Undocumented 3/5 multisig signer 1/5 | `0x23172a552bed9b521dbbaa2eee9331e16d73865c` | n/a | Observed archive |
| `E03` | Fantom | Undocumented 3/5 multisig signer 2/5 | `0x2e6d1acc9be3da65e4990fb7231b5a00e92a29e4` | n/a | Observed archive |
| `E04` | Fantom | Undocumented 3/5 multisig signer 3/5 | `0x40803cf8929cf230d20f7a5e22bda9bf565e0158` | n/a | Observed archive |
| `E05` | Fantom | Undocumented 3/5 multisig signer 4/5 | `0x1f6f6f5778a1f064d080803271a8826bd04c641b` | n/a | Observed archive |
| `E06` | Fantom | Undocumented 3/5 multisig signer 5/5 | `0xd13e25f7fa66281b7d2c14755642a8aac7f794c5` | n/a | Observed archive |
| `E07` | EVM | Treasury history tracked in May 2023 (profile 1) | `0x61df5875063a00de915513c408804c35c18713a8` | n/a | Observed archive |
| `E08` | EVM | Treasury history tracked in May 2023 (profile 2) | `0xde110ff708176f50ac1640abd53663b36cef31e4` | n/a | Observed archive |
| `E09` | Ethereum | Official SPEX proposal (spartacusdao.eth) | `0xc7075024ed83278a27a846d394abbbd015950af5c314a4c0d5dfaf023c081ff9` | n/a | Observed archive |
| `E10` | Ethereum | Community proposal #1 (spacommunity.eth) | `0x5cabc33948f2000b837016f02b74ca4276f2d76cab77c85a27d87dd08dd6b17e` | n/a | Observed archive |
| `E11` | Ethereum | Community proposal #2 (spacommunity.eth) | `0x4996f5b5d6e33ed34638ffcc4dda7d20557b11193260b773eae133c689b63a09` | n/a | Observed archive |
| `E12` | Ethereum | DAI bridge transfer Fantom to Ethereum (09:27:35 UTC) | `0x455752d64c65139d8d37441f915ada2a21597444e8f8f958f097a2caa9ce582e` | 799200 DAI net (800K gross) | Proven on-chain |
| `E13` | Ethereum | DAI bridge transfer Fantom to Ethereum (09:24:23 UTC) | `0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b` | 99900 DAI net (100K gross) | Proven on-chain |
| `E14` | Ethereum | DAI bridge transfer Fantom to Ethereum (09:32:23 UTC) | `0x9ed4233edd53e0e063a5847eb592da8b39f0c1b8c83d18b5d016249cb205b527` | 799200 DAI net (800K gross) | Proven on-chain |
| `E15` | Ethereum | DAI bridge transfer Fantom to Ethereum (09:37:35 UTC) | `0x648d20b934c49d1e9308ebeb4847ea189eafd946a7b2e7e84e52c26d1f24700f` | 699300 DAI net (700K gross) | Proven on-chain |
| `E16` | Ethereum | Canonical Ethereum DAI token contract (live latest totalSupply check) | `0x6b175474e89094c44da98b954eedeac495271d0f` | 4299629690.44 DAI supply at latest (2026-12-03) | Proven on-chain |
| `E17` | Ethereum | Multichain Ethereum DAI custody address (live latest balance proven; 22M DAI on 2023-06-04 archived) | `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe` | 650.95 DAI at latest (2026-12-03) | Proven on-chain |
| `E18` | Fantom | Fantom 6M DAI transfer on 2023-06-07 (1.4M USD and 500K USD FTM residual estimate archived separately) | `0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a` | 6000000 DAI (Fantom) | Proven on-chain |
| `E19` | Ethereum | Ethereum 500K DAI transfer tracked on 2023-08-07 | `0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a` | 500000 DAI | Proven on-chain |
<!-- END:LEDGER_SUMMARY -->

## Defensive remediation tracker

<!-- BEGIN:ACTIONS -->
| ID | Target | Priority | Status | Action |
| :--- | :--- | :--- | :--- | :--- |
| `A01` | Treasury | Urgent | Documented | Publish a complete explorer-linked inventory of all treasury multisigs, active vaults, and off-UI LP contracts. |
| `A02` | AMM Pools | Urgent | Documented | Withdraw healthy liquidity paired with bridge-impaired wrapped tokens via authorized governance to halt constant-product arbitrage drain. |
| `A03` | Allowances | Important | Documented | Revoke residual ERC-20 allowances granted to impaired Multichain routers and deprecated helper contracts. |
| `A04` | Multisig | Important | Documented | Enforce publicly verifiable independent multisig signers, separate operational wallets from reserve custody, and document Read Contract fallbacks. |
| `A05` | Legal Preservation | Important | Documented | Anchor every disputed flow to full transaction hashes and separate issuer-freezable assets (USDC) from non-freezable tokens (DAI). |
<!-- END:ACTIONS -->

## Operational takeaways

Hosted dashboards speed up initial triage, yet raw `Transfer` logs, `Internal Transactions`, and direct `Read Contract` calls remain mandatory during bridge failures. Identifying assets by full contract address prevents blending canonical reserves with impaired bridged wrappers, while early off-UI liquidity detection limits silent AMM drain. Separating verified on-chain receipts from archived observations and unverified leads keeps public incident follow-ups auditable and reproducible.

## License

Released under the MIT License. See [**LICENSE**](LICENSE).
