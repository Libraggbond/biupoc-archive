---
title: WordPress plugin ORDER POST 代码注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2025-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FOzL9wG_jUf12fgXRYb5CPSbvonx49HHf_UQA3OSJynFXK_99mEpij9VbBY2qZwZfyTsHeosHwunE9y2t0io9_ut9wQwDBOaOw
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/order-post/order-post-202-unauthenticated-arbitrary-shortcode-execution
- https://nvd.nist.gov/vuln/detail/CVE-2025-2805
- https://github.com/advisories/GHSA-fp86-6g64-xw6f
- https://www.sentinelone.com/vulnerability-database/cve-2025-2805/
- https://www.wordfence.com/blog/2025/04/wordfence-intelligence-weekly-wordpress-vulnerability-report-april-7-2025-to-april-13-2025/
- https://www.cisa.gov/news-events/bulletins/sb25-104
- https://hackhalt.com/threat/cve-2025-2805/
---

# WordPress plugin ORDER POST 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FOzL9wG_jUf12fgXRYb5CPSbvonx49HHf_UQA3OSJynFXK_99mEpij9VbBY2qZwZfyTsHeosHwunE9y2t0io9_ut9wQwDBOaOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2025-04-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin ORDER POST 2.0.2及之前版本存在代码注入漏洞，该漏洞源于短代码执行验证不足，可能导致任意短代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/order-post/order-post-202-unauthenticated-arbitrary-shortcode-execution
- https://nvd.nist.gov/vuln/detail/CVE-2025-2805
- https://github.com/advisories/GHSA-fp86-6g64-xw6f
- https://www.sentinelone.com/vulnerability-database/cve-2025-2805/
- https://www.wordfence.com/blog/2025/04/wordfence-intelligence-weekly-wordpress-vulnerability-report-april-7-2025-to-april-13-2025/
- https://www.cisa.gov/news-events/bulletins/sb25-104
- https://hackhalt.com/threat/cve-2025-2805/
