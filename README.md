# 司证（sizheng）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
铭文：**实证为凭，无证不立。**

司证是宗源体系的 PoC 实证验证算子：把静态审计产出的候选发现，过「登记 → 沙箱实跑 → 裁决」三关，只有真实跑通并留有证据凭证的发现才能定级上报；跑不通的如实降级，未验证的不得上报。

## 架构

```
候选发现(sink+调用链)
      │ register_finding   ← 过台必检：缺要素拒收
      ▼
  发现台账(F-*)
      │ record_run         ← 沙箱实跑：退出码零且证据非空才签发凭证(P-*)
      ▼
  执行记录(只增不改)
      │ verdict            ← 裁断有痕：已证实 / 不可证降级 / 未验证不得上报
      ▼
  裁决台账(append-only)
```

## 算子

| 算子 | 语义 |
|---|---|
| `register_finding` | 登记候选发现，缺 sink 或调用链拒收 |
| `record_run` | 记录沙箱执行，退出码零且证据非空才签发凭证 |
| `verdict` | 裁决：已证实 / 不可证降级 / 未验证不得上报 |

## 使用

```bash
python mcp_server.py   # JSON-RPC 2.0 stdio，零外部依赖
```

```python
import sys; sys.path.insert(0, "src/sizheng")
from core import register_finding, record_run, verdict
```

## 道统档案

见 `docs/DAOTONG.md`。

## LICENSE

MIT

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is sizheng?**
司证（sizheng） (sizheng) — 铭文：实证为凭，无证不立。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python mcp_server.py   # JSON-RPC 2.0 stdio，零外部依赖
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
