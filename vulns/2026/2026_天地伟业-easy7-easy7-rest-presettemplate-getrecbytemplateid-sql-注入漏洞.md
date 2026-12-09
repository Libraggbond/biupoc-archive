---
title: 天地伟业 Easy7 /Easy7/rest/preSetTemplate/getRecByTemplateId SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 天地伟业
product: 天地伟业Easy7
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ycGG8Pi2WG7wgLuTF8dQEZIW6Pqoa9WIJvHfvrQZNWh5QPD3ENcF0oToL9o68itGpRM637S6diSySLrMl_InPSxouBdMz74uh7zS9JazctGBG7eQCnD7OivjdCT_Td_CNAU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2026-4289
- https://www.sentinelone.com/vulnerability-database/cve-2026-4289/
- https://github.com/advisories/GHSA-7w3v-mfh5-q7x3
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-25839
- https://radar.offseq.com/threat/cve-2026-4289-sql-injection-in-tiandy-easy7-integr-ae21908d
- https://www.redpacketsecurity.com/cve-alert-cve-2026-4289-tiandy-easy7-integrated-management-platform/
- https://cvepremium.circl.lu/vuln/CVE-2026-4289
- https://www.thehackerwire.com/vendor/tiandy/
---

# 天地伟业 Easy7 /Easy7/rest/preSetTemplate/getRecByTemplateId SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ycGG8Pi2WG7wgLuTF8dQEZIW6Pqoa9WIJvHfvrQZNWh5QPD3ENcF0oToL9o68itGpRM637S6diSySLrMl_InPSxouBdMz74uh7zS9JazctGBG7eQCnD7OivjdCT_Td_CNAU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：天地伟业Easy7
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

天地伟业是中国领先的智能安防解决方案提供商，专注于视频监控、智能交通、智慧城市等领域的产品研发和系统集成。Easy7 是天地伟业推出的一款综合管理平台，广泛应用于安防监控、楼宇管理、智能交通等场景。天地伟业 Easy7 综合管理平台的 /Easy7/rest/preSetTemplate/getRecByTemplateId 接口存在 SQL 注入漏洞。攻击者可以通过构造恶意的 SQL 语句，未经授权访问数据库，获取敏感信息如用户密码、系统配置等，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2026-4289
- https://www.sentinelone.com/vulnerability-database/cve-2026-4289/
- https://github.com/advisories/GHSA-7w3v-mfh5-q7x3
- https://dbugs.ptsecurity.com/vulnerability/PT-2026-25839
- https://radar.offseq.com/threat/cve-2026-4289-sql-injection-in-tiandy-easy7-integr-ae21908d
- https://www.redpacketsecurity.com/cve-alert-cve-2026-4289-tiandy-easy7-integrated-management-platform/
- https://cvepremium.circl.lu/vuln/CVE-2026-4289
- https://www.thehackerwire.com/vendor/tiandy/
