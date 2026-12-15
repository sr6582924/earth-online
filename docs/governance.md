**English** · [简体中文](governance.zh-CN.md)

# Map revision voting · draft 1

Design only. No token, trading, mining or voting by wealth. The pilot covers two competing edits. A chain records the accepted decision. It cannot verify what exists on the ground.

## Before anyone starts

Query the shared spatial index for existing features, current revisions and active tasks by footprint, layer and capture period. Show overlapping work before opening a job. Offer collaboration, correction or an independent alternative. A task notice expires after 72 hours without progress and grants no ownership. Offline work can still overlap.

Match candidates by canonical feature, layer, observation period and base revision. Reconcile aliases and cross-border footprints with neighbors first. Identical artifact hashes share one candidate and retain contributor credits off-chain. Review near duplicates manually. Merge compatible parts and separate historical observations. Two adjacent blocks sharing only an edge do not compete.

## Pilot ballot

1. Require privacy, rights, evidence, geometry and seam checks before voting. Hold disputed evidence for review. A sole valid submission uses normal independent review. With more than two alternatives, pause for consolidation without discarding anyone by submission order.
2. Freeze the base, two artifact hashes, rules and eligible roster. Invite five independent reviewers from a vetted pool, excluding contributors and conflicts. Use one verified person per seat. Record conflicts and check for duplicate identities. A wallet does not establish uniqueness.
3. Show anonymous A/B previews against the same evidence and neighbor views. Compare documented accuracy, alignment and usability. Accept one signed A or B vote per reviewer bound to the round and hashes. Abstentions do not count. Keep totals hidden until the 48-hour close.
4. Require at least three valid votes. Higher count wins. A tie or insufficient turnout leaves the prior revision in place. Try once more with a new panel, then defer unresolved work. Allow 24 hours for evidence-based challenges. Independent review can invalidate a round and require a new vote. Never promote a runner-up automatically.
5. Before finalization, recheck eligibility, rights, content digests and affected base revisions. A stale base requires rebasing, review and a new ballot. New evidence can reopen a completed decision.

## Proposed permissioned blockchain

Independent community operators would validate signed decisions using the same rules. Start a network only when independent operators exist. Keep consensus separate from map voting. A local log is sufficient for early experiments.

Commit only an opaque scope ID, prior head digest, unique round ID, winning package SHA-256, aggregate tally, rule version and decision certificate digest. The certificate covers signed ballots and review evidence off-chain for authorized audit. Exclude personal identifiers, raw captures, GPS traces and losing assets from the ledger. Screen even metadata for disclosure risk.

Require a unique round and atomic comparison of all affected heads. A conflict aborts the update. After chain finality, switch the viewer to the verified build. Retry failed delivery idempotently. During outages keep the last safe release. Quarantine a harmful asset immediately and append a revocation or replacement decision. Remove affected off-chain data where required. A fork can choose its own trusted operators and heads.

## Worked example

The [west](../examples/west.json) and [east](../examples/east.json) blocks stay separate. Two versions of the same west building compete. A wins 3–2, so only A's package digest becomes the new building head after review. East remains unchanged unless a shared seam must be rebuilt. At 2–2 with one abstention, neither advances.

[Executable examples](../tests/test_governance.py) cover duplicate routing and vote outcomes with simulated identities. They omit real spatial matching, identity verification, signatures, timers, storage and blockchain consensus.
