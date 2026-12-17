# tools/

数据流水线共三个脚本，按顺序运行即可重新生成全部产物。默认只依赖 Python 3 标准库。

| 步骤 | 命令 | 输入 | 输出 |
|---|---|---|---|
| 1（可选） | `python tools/fetch_zotero.py` | 本机 Zotero 本地 API（`http://127.0.0.1:23119`，分类 `JDBYH68J`「Bessel Beam」及其子分类） | `data/zotero_raw.json` |
| 2 | `python tools/build_data.py` | `data/zotero_raw.json` + `data/annotations.json` + `data/i18n/labels.json` | `data/beams.json`（含校验） |
| 3 | `python tools/build_site.py` | `data/beams.json` + `data/i18n/{labels,abbr}.json` | `assets/data.js`、`README.md`、`README.en.md` |

## 说明

- `fetch_zotero.py` 只读访问 Zotero 本地 API，不修改 Zotero 库；需要 Zotero 桌面端运行并在
  设置 → 高级 中启用「允许其他应用程序与本机 Zotero 通信」（`extensions.zotero.httpServer.localAPI.enabled = true`）。
- `annotations.json` 是人工标注层，按 Zotero item key 索引；每条必填字段：
  `track`、`relevance`、`doc_type`、`band`、`beam_type`、`methods[]`、`features[]`、`apps[]`、
  `contribution` / `contribution_en`、`highlight` / `highlight_en`、`org`、`country`、`affiliation`，
  可选覆盖 `date`、`doi`、`url`、`venue`、`venue_short`、`venue_type`、`volume`、`issue`、`pages`。
- `build_data.py` 会校验：标注键与 Zotero 条目一一对应；所有枚举取值在 `tools/../data/i18n/labels.json`
  中有中英标签；`org` / `country` 有英文名；代码按日期从旧到新赋为 `B001…`。
- `build_site.py` 生成的 `assets/data.js`、`README.md`、`README.en.md` 请勿手改，改数据请改 `data/` 下的源文件后重跑。
