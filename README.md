# On-chain treasury analysis methodology: Spartacus Deflect and the Multichain bridge incident (May to August 2023)

Defensive, anonymized technical write-up documenting a read-only public investigation workflow applied between May and August 2023 when the Multichain cross-chain bridge crisis affected Spartacus Deflect.

Maintained as part of the public defensive analysis portfolio at `tokenoverflow.xyz`. A standalone formatted report view is available in [**index.html**](index.html).

## Scope and disclosure boundaries

This note documents a repeatable public on-chain methodology built strictly on open ledger records (Etherscan, compatible EVM block explorers, verified contract source code, and DeBank).

Personal wallet addresses, historical handles, private messages, and attribution to natural persons are excluded by design. All technical findings and defensive hardening proposals described below were shared publicly on the protocol's community Discord server during the May to August 2023 incident window, alongside collective token-holder governance tracking and legal action efforts. The workflow is strictly descriptive and read-only: it involves no smart contract security audit claim, no legal counsel role, no wallet interaction, and no financial advice.

## Why bridge failures create treasury blind spots

When cross-chain bridge routers stall or lose backing custody, DAO and protocol treasuries holding bridged representations face two immediate visibility failures:

1. Hosted front-end dashboards only query a hardcoded list of active contracts. Legacy liquidity pools, staking gauges, and older treasury vaults disappear from the web interface while still holding capital on-chain.
2. Portfolio summaries group tokens by ticker symbol rather than contract address, blending redeemable canonical reserves with Multichain-bridged representations (`anyToken` or bridge-minted wrappers) whose backing on the origin chain is impaired.

During the Multichain disruption, evaluating real treasury exposure required bypassing front-end summaries and reconstructing positions directly from ledger events and contract storage.

## Read-only on-chain methodology

### Step 1: Reconciling Etherscan logs against DeBank discovery

Begin from publicly documented treasury, multisig, and timelock addresses, then compare two distinct data layers:

- DeBank provides rapid multi-chain discovery across EVM networks, surfacing indexed liquidity pools and lending positions tied to the same address. Treat every DeBank figure as an unverified lead (`observed via third-party indexer`) until confirmed on the block explorer.
- Etherscan (alongside the target chain's EVM explorer) provides the authoritative event record. Inspect external transactions, `Internal Transactions` (where multisig `execTransaction` calls and router movements appear), and `Token Transfers (ERC-20)` in chronological order.

Whenever an ERC-20 `Transfer` log shows LP shares or receipt tokens entering a treasury address without a matching outbound transfer or burn to the zero address, yet the position is missing from both the protocol UI and DeBank, flag that contract for direct state inspection.

### Step 2: Locating off-UI liquidity and reading verified contracts

During the Spartacus Deflect investigation, treasury-linked liquidity remained deployed on-chain outside the public web interface. Surfacing and qualifying those positions relies on four checks:

1. Reconstruct net token balances from raw `Transfer` events to isolate unredeemed LP tokens, vault shares, and staking receipts.
2. Read verified smart contract code to trace funds during investigations: open the verified Solidity source on the block explorer to map storage variables, deposit accounting, and withdrawal access controls (`owner`, `governance`, `treasury`, or multisig modifiers).
3. Query contract state directly through the explorer's `Read Contract` tab (`token0`, `token1`, `getReserves`, `totalSupply`, `balanceOf`, `userInfo`) to confirm exact on-chain holdings (`proven on-chain`).
4. Check constant-product AMM contagion risk: if an off-UI liquidity pool pairs a healthy reserve token with an impaired Multichain-bridged asset, arbitrageurs selling the devalued bridged token into the `x * y = k` pool will drain the healthy side until governance withdraws the LP position.

### Step 3: Evidence grading and exposure classification

Separate verified ledger state from third-party indexer views and classify every position before publishing community updates:

| Exposure class | Verification method | Evidence tier | Defensive priority |
| :--- | :--- | :--- | :--- |
| Canonical liquid reserves | Direct `balanceOf` check on canonical token contract held by verified multisig | Proven on-chain | Preserve custody thresholds and monitor outbound transactions |
| Off-UI LP or staked positions | Positive `balanceOf` or `userInfo` on verified pair or gauge omitted by front-end UI | Proven on-chain | Document publicly; evaluate urgent withdrawal if paired with bridge-impaired tokens |
| Multichain-exposed tokens | Underlying contract minted by or reliant on Multichain bridge custody (`token0` / `token1` check) | Proven on-chain | Segregate in treasury accounting; avoid valuing at par with canonical assets |
| Residual ERC-20 allowances | Non-zero `allowance(treasury, spender)` granted to legacy routers or bridge contracts | Proven on-chain | Queue revocation transactions via multisig to remove secondary drain vectors |

## Defensive hardening and public community sharing

During the May to August 2023 Spartacus Deflect review, treasury protection proposals grounded in the Etherscan and DeBank findings were shared publicly on the protocol's community Discord server so token holders and contributors could act on verified on-chain positions, including off-UI liquidity.

As a general defensive playbook for any DAO or protocol treasury facing a cross-chain bridge failure, verified ledger findings translate into four standard hardening actions:

1. Publish a complete, explorer-linked inventory of treasury multisigs, active vaults, and off-UI liquidity contracts so token holders can verify reserves without relying on the hosted front-end.
2. Isolate healthy liquidity from bridge-impaired AMM pairs through authorized governance or multisig withdrawals where contract permissions allow, preventing constant-product arbitrage leakage.
3. Revoke residual ERC-20 token approvals pointing to impaired bridge routers and deprecated helper contracts.
4. Enforce least-privilege multisig hygiene by reviewing signer thresholds, separating routine operational wallets from reserve custody, and documenting direct `Read Contract` verification steps as a permanent fallback.

## Collective holder legal actions and asset-preservation constraints

Beyond technical treasury monitoring during the Multichain bridge disruption, the Spartacus incident also involved a token-holder collective pursuing legal actions over unilateral treasury control and governance non-enforcement. My contribution remained strictly on the technical and analytical side (on-chain treasury tracing and governance monitoring), without acting as legal counsel or a solo plaintiff.

From an investigation and asset-recovery perspective, documenting on-chain positions during an active dispute requires separating technical custody properties from judicial enforceability:

- **Issuer-level freeze vs non-freezable assets**: Centrally administered stablecoins such as USDC can be frozen at a targeted wallet address by their issuer (Circle) pursuant to a court order, whereas decentralized stablecoins such as DAI cannot be frozen at the token contract level.
- **Cross-border enforcement and evidentiary discipline**: Because cross-border recovery depends on verifiable ledger records and judicial orders, every treasury flow, multisig interaction, and bridged transfer must be anchored to raw block-explorer transaction hashes and verified contract reads rather than mutable front-end screenshots.
- **Public preservation of governance records**: Archiving ignored Snapshot votes, treasury transfer sequences, and off-UI liquidity proofs protects holders against disputed narratives while avoiding unfounded attribution to natural persons.

## Operational takeaways

Front-end dashboards and portfolio aggregators accelerate initial triage, yet neither replaces raw `Transfer` logs and `Internal Transactions` during a bridge crisis. Identifying token contracts by full address rather than ticker symbol prevents conflating canonical reserves with impaired bridged wrappers, and locating off-UI liquidity early closes silent AMM arbitrage exposure before healthy reserves are depleted. When governance disputes escalate into collective legal proceedings, strict evidence grading and clear separation between freezable and non-freezable on-chain assets become essential to preserving actionable records.

## License

Released under the MIT License. See [**LICENSE**](LICENSE).
