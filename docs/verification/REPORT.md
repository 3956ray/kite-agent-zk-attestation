# Kite Agent ZK Attestation · Verification Report

下表的执行结果仅对应运行脚本的检出版本。阶段来自 Feature Map，独立分支结果见下方记录。

模拟查询测试及构建通过。未连接真实网络。

- [2026-12-21 分支验证记录](2026-12-21.md)

- `npm test -- test/inspect-testnet.test.ts` 退出码 0
- `npm run build` 退出码 0

| ID | 功能 | 阶段 | 本轮证据 |
|---|---|---|---|
| A01 | 合约状态及事件 | 两分支通过 | [模拟 RPC 测试](../../test/inspect-testnet.test.ts) |
| A02 | 收据参数 | 收据分支通过 | 本脚本未单独判定 |
| A03 | 收据匹配 | 收据分支通过 | 本脚本未单独判定 |
| A04 | Agent 与收据组合查询 | 收据分支通过 | 本脚本未单独判定 |
| A05 | Kite 测试网复核 | 未执行 | 本脚本未单独判定 |
| A06 | 固定历史区间 | 区块分支通过 | 本脚本未单独判定 |

[验收条件](FEATURE_MAP.md) · 由 LangGraph 生成，版本记录见 Git 历史。
