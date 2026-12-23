# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 司证是宗源体系的 PoC 实证验证算子：把静态审计产出的候选发现，过「登记 → 沙箱实跑 → 裁决」三关，只有真实跑通并留有证据凭证的发现才能定级上报；跑不通的 | README 审读 | 阅读 README.md 开头定位节 | 定位与仓库内容一致 |
| 可经 `python` 运行 | 命令实测 | `python mcp_server.py   # JSON-RPC 2.0 stdio，零外部依赖` | 命令可跑通，输出与 README 一致 |

## 证据待补

本仓为存量仓，产品能力的逐项对账表待补；当前以 README 为权威说明，未在此编造数值。

## 一键复现

```bash
python mcp_server.py   # JSON-RPC 2.0 stdio，零外部依赖

```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
