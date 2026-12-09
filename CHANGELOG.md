# 更新日志

本文件记录每次归档变动。由 `scripts/changelog.py` 自动生成上游同步条目，本地补录手工追加。

## 2026-12-09 本地补录（第二条）

- 新增 1 条手工分析记录：浪潮GSP企业管理软件 `AppFrameworkWebService.SaveUserConfigSafely` 未认证反序列化（授权测试补录，含可复现 HTTP 载荷），测试对象已脱敏。
- 与已补录的 `GSPUpdaterWebService` 属同产品不同接口，已作为两条独立记录保存。
- 快照：31,932 → **31,933** 条，含 PoC 10,952 → **10,953** 条。

## 2026-12-09 本地补录 + 源站增量

- 新增 1 条手工分析记录：浪潮GSP企业管理软件 `GSPUpdaterWebService.asmx` 反序列化（授权测试补录，含可复现 HTTP 载荷），测试对象已脱敏。
- 该记录保存在 `local/records.jsonl`，重跑 `scripts/parse.py` 不会覆盖其 Markdown 与载荷。
- 同步源站新增 3 条记录（2026-12-09 发布）。
- 快照：31,928 → **31,932** 条，含 PoC 10,951 → **10,952** 条。

## 2026-12-09 首次全量归档

- 来源：<https://poc.biu.life>，sitemap 全量 31,961 条 URL，成功 31,928 条。
- 含公开 PoC 10,951 条（nuclei YAML 10,126 / HTTP 原始请求 825），覆盖 7,247 个 CVE。
