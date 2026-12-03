# Incident log: On-chain treasury incident follow-up: Spartacus Deflect and the Multichain bridge crisis (2022 to 2023)

Chronological UTC follow-up and verifiable public on-chain ledger associated with [**README.md**](README.md).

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

## UTC incident timeline

<!-- BEGIN:TIMELINE -->
| Timestamp (UTC) | Phase | Event | Reference | Evidence tier |
| :--- | :--- | :--- | :--- | :--- |
| 2021-10-25 18:09 UTC | Context | Spartacus launches on Fantom (OlympusDAO fork) followed by Spartacadabra in November 2021. | n/a | Observed archive |
| 2021-12-05 11:20:57 UTC | Treasury | Verified Fantom USDC transfer of 5,042,918.28 USDC settled at block 24055657 (token 0x04068da6c83afcfa0e13ba15a6696662335d5b75). | `0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b` ([**FtmScan**](https://ftmscan.com/tx/0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b)) | Proven on-chain |
| 2022-08-03 15:46 UTC | Governance | Public governance dispute opens over treasury transparency and prolonged SPEX delivery delays. | n/a | Observed archive |
| 2022-08-06 09:03 UTC | Governance | Parallel community vote on spacommunity.eth surpasses participation on the official spartacusdao.eth SPEX proposal. | `0x5cabc33948f2000b837016f02b74ca4276f2d76cab77c85a27d87dd08dd6b17e` ([**Snapshot**](https://snapshot.org/#/spacommunity.eth/proposal/0x5cabc33948f2000b837016f02b74ca4276f2d76cab77c85a27d87dd08dd6b17e)) | Observed archive |
| 2022-08-09 20:18 UTC | Governance | The December 5 2021 Fantom transaction is cited in community governance discussions and attributed to the Spartacadabra LBP and protocol developer. | `0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b` ([**FtmScan**](https://ftmscan.com/tx/0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b)) | Observed archive |
| 2022-08-12 00:00 UTC | Governance | Inventory of 5 addresses in the advertised 3-of-5 multisig with no documented independent signers. | `0x23172a552bed9b521dbbaa2eee9331e16d73865c` ([**DeBank**](https://debank.com/profile/0x23172a552bed9b521dbbaa2eee9331e16d73865c)) | Observed archive |
| 2022-09-22 00:00 UTC | Governance | Second community governance proposal published on spacommunity.eth with no execution by protocol operators. | `0x4996f5b5d6e33ed34638ffcc4dda7d20557b11193260b773eae133c689b63a09` ([**Snapshot**](https://snapshot.org/#/spacommunity.eth/proposal/0x4996f5b5d6e33ed34638ffcc4dda7d20557b11193260b773eae133c689b63a09)) | Observed archive |
| 2023-05-12 00:00 UTC | Legal | Assessment of judicial freeze mechanisms: address-level USDC freezes via Circle versus non-freezable DAI contracts. | n/a | Observed archive |
| 2023-05-24 15:03 UTC | Bridge | Multichain stalls begin: DeBank history tracking on treasury-linked profiles and proposals to migrate out of Fantom. | `0x61df5875063a00de915513c408804c35c18713a8` ([**DeBank**](https://debank.com/profile/0x61df5875063a00de915513c408804c35c18713a8/history)) | Observed archive |
| 2023-06-04 09:24:23 UTC | Tracing | Four Ethereum settlements between 09:24:23 and 09:37:35 UTC (blocks 17406340 to 17406406) deliver 2,397,600 DAI net (99,900, 799,200, 799,200, and 699,300 DAI after 0.1% bridge fee on 2.4M DAI gross; posted live between 09:30 and 09:37 UTC). | `0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b` ([**Etherscan**](https://etherscan.io/tx/0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b)) | Proven on-chain |
| 2023-06-04 09:41 UTC | Bridge | Archived inspection reported 22M DAI on 0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe omitted by the Multichain web UI (historical block state requires an archive node; live latest check on 2026-12-03 shows 650.95 DAI remaining). | `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe` ([**Etherscan**](https://etherscan.io/token/0x6b175474e89094c44da98b954eedeac495271d0f?a=0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe)) | Observed archive |
| 2023-06-07 04:44:43 UTC | Tracing | Verified Fantom DAI transfer of 6,000,000 DAI settled at block 63705283 (token 0x8d11ec38a3eb5e956b052f67da8bdc9bef8abf3e). | `0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a` ([**FtmScan**](https://ftmscan.com/tx/0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a)) | Proven on-chain |
| 2023-06-07 06:13 UTC | Treasury | Archived community estimate places remaining Fantom exposure at 1.4M USD to bridge and 500K USD in FTM. | n/a | Observed archive |
| 2023-07-14 00:00 UTC | Bridge | Terminal Multichain collapse: Fantom to Ethereum exits halt and bridged USDC depegs below 0.10 USD. | n/a | Observed archive |
| 2023-08-07 10:30:23 UTC | Tracing | Verified Ethereum transfer of 500,000 DAI settled at block 17862471 (logged at 10:31 UTC during post-collapse monitoring). | `0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a` ([**Etherscan**](https://etherscan.io/tx/0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a)) | Proven on-chain |
<!-- END:TIMELINE -->

## Public on-chain evidence ledger

<!-- BEGIN:LEDGER -->
| ID | Chain | Kind | Role | Full identifier | Amount / asset | Explorer | Evidence tier |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `E01` | Fantom | `tx` | Fantom USDC transfer on 2021-12-05 (cited in Aug 2022 LBP dispute; wallet attribution archived) | `0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b` | 5042918.28 USDC (Fantom) | [**FtmScan**](https://ftmscan.com/tx/0x08219e2e935cfd461da61fa88d5993a319abaced1068eaf9b0db9bfd2756f35b) | Proven on-chain |
| `E02` | Fantom | `multisig` | Undocumented 3/5 multisig signer 1/5 | `0x23172a552bed9b521dbbaa2eee9331e16d73865c` | n/a | [**DeBank**](https://debank.com/profile/0x23172a552bed9b521dbbaa2eee9331e16d73865c) | Observed archive |
| `E03` | Fantom | `multisig` | Undocumented 3/5 multisig signer 2/5 | `0x2e6d1acc9be3da65e4990fb7231b5a00e92a29e4` | n/a | [**DeBank**](https://debank.com/profile/0x2e6d1acc9be3da65e4990fb7231b5a00e92a29e4) | Observed archive |
| `E04` | Fantom | `multisig` | Undocumented 3/5 multisig signer 3/5 | `0x40803cf8929cf230d20f7a5e22bda9bf565e0158` | n/a | [**DeBank**](https://debank.com/profile/0x40803cf8929cf230d20f7a5e22bda9bf565e0158) | Observed archive |
| `E05` | Fantom | `multisig` | Undocumented 3/5 multisig signer 4/5 | `0x1f6f6f5778a1f064d080803271a8826bd04c641b` | n/a | [**DeBank**](https://debank.com/profile/0x1f6f6f5778a1f064d080803271a8826bd04c641b) | Observed archive |
| `E06` | Fantom | `multisig` | Undocumented 3/5 multisig signer 5/5 | `0xd13e25f7fa66281b7d2c14755642a8aac7f794c5` | n/a | [**DeBank**](https://debank.com/profile/0xd13e25f7fa66281b7d2c14755642a8aac7f794c5) | Observed archive |
| `E07` | EVM | `wallet` | Treasury history tracked in May 2023 (profile 1) | `0x61df5875063a00de915513c408804c35c18713a8` | n/a | [**DeBank**](https://debank.com/profile/0x61df5875063a00de915513c408804c35c18713a8/history) | Observed archive |
| `E08` | EVM | `wallet` | Treasury history tracked in May 2023 (profile 2) | `0xde110ff708176f50ac1640abd53663b36cef31e4` | n/a | [**DeBank**](https://debank.com/profile/0xde110ff708176f50ac1640abd53663b36cef31e4/history) | Observed archive |
| `E09` | Ethereum | `proposal` | Official SPEX proposal (spartacusdao.eth) | `0xc7075024ed83278a27a846d394abbbd015950af5c314a4c0d5dfaf023c081ff9` | n/a | [**Snapshot**](https://snapshot.org/#/spartacusdao.eth/proposal/0xc7075024ed83278a27a846d394abbbd015950af5c314a4c0d5dfaf023c081ff9) | Observed archive |
| `E10` | Ethereum | `proposal` | Community proposal #1 (spacommunity.eth) | `0x5cabc33948f2000b837016f02b74ca4276f2d76cab77c85a27d87dd08dd6b17e` | n/a | [**Snapshot**](https://snapshot.org/#/spacommunity.eth/proposal/0x5cabc33948f2000b837016f02b74ca4276f2d76cab77c85a27d87dd08dd6b17e) | Observed archive |
| `E11` | Ethereum | `proposal` | Community proposal #2 (spacommunity.eth) | `0x4996f5b5d6e33ed34638ffcc4dda7d20557b11193260b773eae133c689b63a09` | n/a | [**Snapshot**](https://snapshot.org/#/spacommunity.eth/proposal/0x4996f5b5d6e33ed34638ffcc4dda7d20557b11193260b773eae133c689b63a09) | Observed archive |
| `E12` | Ethereum | `tx` | DAI bridge transfer Fantom to Ethereum (09:27:35 UTC) | `0x455752d64c65139d8d37441f915ada2a21597444e8f8f958f097a2caa9ce582e` | 799200 DAI net (800K gross) | [**Etherscan**](https://etherscan.io/tx/0x455752d64c65139d8d37441f915ada2a21597444e8f8f958f097a2caa9ce582e) | Proven on-chain |
| `E13` | Ethereum | `tx` | DAI bridge transfer Fantom to Ethereum (09:24:23 UTC) | `0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b` | 99900 DAI net (100K gross) | [**Etherscan**](https://etherscan.io/tx/0xdfde8f342d1d338aa21d58d64e611cca32c8dcaa0d269a7f3af423ee4b5f360b) | Proven on-chain |
| `E14` | Ethereum | `tx` | DAI bridge transfer Fantom to Ethereum (09:32:23 UTC) | `0x9ed4233edd53e0e063a5847eb592da8b39f0c1b8c83d18b5d016249cb205b527` | 799200 DAI net (800K gross) | [**Etherscan**](https://etherscan.io/tx/0x9ed4233edd53e0e063a5847eb592da8b39f0c1b8c83d18b5d016249cb205b527) | Proven on-chain |
| `E15` | Ethereum | `tx` | DAI bridge transfer Fantom to Ethereum (09:37:35 UTC) | `0x648d20b934c49d1e9308ebeb4847ea189eafd946a7b2e7e84e52c26d1f24700f` | 699300 DAI net (700K gross) | [**Etherscan**](https://etherscan.io/tx/0x648d20b934c49d1e9308ebeb4847ea189eafd946a7b2e7e84e52c26d1f24700f) | Proven on-chain |
| `E16` | Ethereum | `token` | Canonical Ethereum DAI token contract (live latest totalSupply check) | `0x6b175474e89094c44da98b954eedeac495271d0f` | 4299629690.44 DAI supply at latest (2026-12-03) | [**Etherscan**](https://etherscan.io/token/0x6b175474e89094c44da98b954eedeac495271d0f) | Proven on-chain |
| `E17` | Ethereum | `pool` | Multichain Ethereum DAI custody address (live latest balance proven; 22M DAI on 2023-06-04 archived) | `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe` | 650.95 DAI at latest (2026-12-03) | [**Etherscan**](https://etherscan.io/token/0x6b175474e89094c44da98b954eedeac495271d0f?a=0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe) | Proven on-chain |
| `E18` | Fantom | `tx` | Fantom 6M DAI transfer on 2023-06-07 (1.4M USD and 500K USD FTM residual estimate archived separately) | `0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a` | 6000000 DAI (Fantom) | [**FtmScan**](https://ftmscan.com/tx/0xb02f3ff01dc8c1f56270db5e978bebf1f22a1f350a64f47e7672650b1e43ba5a) | Proven on-chain |
| `E19` | Ethereum | `tx` | Ethereum 500K DAI transfer tracked on 2023-08-07 | `0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a` | 500000 DAI | [**Etherscan**](https://etherscan.io/tx/0xa4ecdf9955ee832225ea4d3c44ff5bd9aa081a118aeefaf5caec1836e531751a) | Proven on-chain |
<!-- END:LEDGER -->

## Verified facts vs open questions

### Verified or archived public facts

All 19 rows in `data/ledger_checks.csv` record full 42-character or 66-character hexadecimal protocol identifiers observed during the 2021 to 2023 window across Fantom, Ethereum, and Snapshot. On `2026-12-03`, running `verification/verify_readonly.py --live` verified 9 entries directly on-chain: 7 receipts with exact `status=0x1`, block numbers, token contracts, and raw ERC-20 `Transfer` amounts (`E01` `5,042,918.28` Fantom `USDC` at block `24055657`; `E13`, `E12`, `E14`, `E15` totaling `2,397,600 DAI` net across Ethereum blocks `17406340` to `17406406`; `E18` `6,000,000` Fantom `DAI` at block `63705283`; `E19` `500,000` Ethereum `DAI` at block `17862471`) plus 2 live `latest` contract calls (`E16` `DAI` total supply and `E17` showing `650.95 DAI` remaining on `0xc564ee9f21ed8a2d8e7e76c085740d5e4c5fafbe`).

### Open questions and verification scope

The historical `22M DAI` balance reported on `2023-06-04` and its omission from the Multichain web UI remain tagged `Observed archive` in `data/timeline_events.csv`, because public non-archive RPC endpoints return `HTTP 403` on historical block state queries (`block 17406406`). Likewise, wallet attribution for `E01`, the June 7 `1.4M USD` residual treasury estimate, the five multisig signer addresses (`E02` to `E06`), two historical DeBank profiles (`E07`, `E08`), and three Snapshot proposals (`E09` to `E11`) remain `Observed archive`. Off-chain community discussions, private messages, and non-protocol wallets stay excluded from this public dossier.

## Reproducible read-only verification

Preview the planned JSON-RPC queries without opening any network connection:

```bash
python3 verification/verify_readonly.py --ledger data/ledger_checks.csv --dry-run
```

Run live read-only queries against whitelisted public Ethereum and Fantom RPC endpoints to verify receipt statuses, block numbers, and exact ERC-20 `Transfer` logs:

```bash
python3 verification/verify_readonly.py --ledger data/ledger_checks.csv --live
```
