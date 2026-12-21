---
name: verify-kite-attestation
description: Refresh the Feature Map and evidence report for kite-agent-zk-attestation read-only inspection and receipt lookup. Use only within this repository.
---

Confirm the origin and branch with git remote -v and git status -sb. Read [Feature Map](../../../docs/verification/FEATURE_MAP.md). Keep IDs stable. For each change record the expected behavior, observed result and evidence, following the pstack approach of defining acceptance before implementation.

Run from the repository root with Python 3.11+ and uv, after installing the locked Node dependencies per upstream CI:

```sh
uv run --no-project --with langgraph==1.3.5 python .agents/skills/verify-kite-attestation/report.py
```

The LangGraph workflow reads the map, checks evidence and writes [REPORT.md](../../../docs/verification/REPORT.md). Review its diff. Preserve failures and skipped cases. The inspector suite uses mocked RPC. Check the named cases in test/inspect-testnet.test.ts before extending coverage. Do not assign local receipt work to the upstream baseline.
Never infer a settlement from a receipt hash. This workflow neither sends transactions nor publishes changes.
