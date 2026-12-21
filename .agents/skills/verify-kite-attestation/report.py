"""Refresh the report from the repository root. No model or wallet required."""
from pathlib import Path
import re
import subprocess
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

DOCS = Path("docs/verification")


class State(TypedDict, total=False):
    rows: dict[str, list[str]]
    checks: list[str]
    failed: bool


def collect(state: State):
    rows = {}
    for line in (DOCS / "FEATURE_MAP.md").read_text().splitlines():
        if not line.startswith("| A"):
            continue
        key, name, expected, stage = (cell.strip() for cell in line.strip("|").split("|"))
        if key in rows or not re.fullmatch(r"A[0-9]{2}", key) or not all((name, expected, stage)):
            raise ValueError(line)
        rows[key] = [name, expected, stage]
    if not {f"A{n:02}" for n in range(1, 6)} <= rows.keys():
        raise ValueError("Missing baseline feature")
    return {"rows": rows}


def verify(state: State):
    checks = []
    failed = False
    for command in (["npm", "test", "--", "test/inspect-testnet.test.ts"], ["npm", "run", "build"]):
        code = subprocess.run(command, check=False).returncode
        failed |= code != 0
        checks.append(f"`{' '.join(command)}` 退出码 {code}")
    return {"checks": checks, "failed": failed}


def render(state: State):
    lines = ["# Kite Agent ZK Attestation · Verification Report", "",
             "目标为区分上游查询工具、未发布功能和真实链上验证。", "",
             "检查失败，请查阅运行日志。" if state["failed"] else "模拟查询测试及构建通过。未连接真实网络。", ""]
    lines.extend("- " + check for check in state["checks"])
    lines += ["", "| ID | 功能 | 阶段 | 本轮证据 |", "|---|---|---|---|"]
    for key, (name, expected, stage) in state["rows"].items():
        evidence = "未执行功能验证"
        if key == "A01" and not state["failed"]:
            evidence = "[模拟 RPC 测试](../../test/inspect-testnet.test.ts)"
        lines.append(f"| {key} | {name} | {stage} | {evidence} |")
    lines += ["", "[验收条件](FEATURE_MAP.md) · 由 LangGraph 生成，版本记录见 Git 历史。"]
    (DOCS / "REPORT.md").write_text("\n".join(lines) + "\n")
    return {}


if __name__ == "__main__":
    graph = StateGraph(State)
    graph.add_node(collect)
    graph.add_node(verify)
    graph.add_node(render)
    graph.add_edge(START, "collect")
    graph.add_edge("collect", "verify")
    graph.add_edge("verify", "render")
    graph.add_edge("render", END)
    result = graph.compile().invoke({})
    raise SystemExit(int(result["failed"]))
