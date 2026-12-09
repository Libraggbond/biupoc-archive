---
title: WordPress plugin Content Snippet Manager 跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i47uJ2YcnhF1pHG1g_kbAoQk6azwL_9b0HrWAzx6SMY52EyBjOlGdjJiRn0RTtP1Xl2q_n4qwzcQV9ggSl87T2QLVo-FKc2UaAYEZ5IYxuBZLokEPdaRtaf7I1E
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-26759/
- https://patchstack.com/database/wordpress/plugin/content-snippet-manager/vulnerability/wordpress-content-snippet-manager-plugin-1-1-5-csrf-to-stored-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-26759?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-26759
- https://github.com/advisories/GHSA-m687-fv5p-8fpv
- https://vulnerability.circl.lu/search?vendor=alexvtn&product=Content+Snippet+Manager
- https://cve.imfht.com/ti_screenshot/2025-02-17/webpage-2025-02-17T16-32-06.002Z-23bf5bd7d719dd4d6eeb.pdf
- https://solidwp.com/blog/wordpress-vulnerability-report-february-19-2025/
- https://www.wordfence.com/blog/2025/02/wordfence-intelligence-weekly-wordpress-vulnerability-report-february-10-2025-to-february-16-2025/
---

# WordPress plugin Content Snippet Manager 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i47uJ2YcnhF1pHG1g_kbAoQk6azwL_9b0HrWAzx6SMY52EyBjOlGdjJiRn0RTtP1Xl2q_n4qwzcQV9ggSl87T2QLVo-FKc2UaAYEZ5IYxuBZLokEPdaRtaf7I1E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Content Snippet Manager 1.1.5版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造 (CSRF) 漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-26759/
- https://patchstack.com/database/wordpress/plugin/content-snippet-manager/vulnerability/wordpress-content-snippet-manager-plugin-1-1-5-csrf-to-stored-xss-vulnerability
- https://cve.imfht.com/detail/CVE-2025-26759?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-26759
- https://github.com/advisories/GHSA-m687-fv5p-8fpv
- https://vulnerability.circl.lu/search?vendor=alexvtn&product=Content+Snippet+Manager
- https://cve.imfht.com/ti_screenshot/2025-02-17/webpage-2025-02-17T16-32-06.002Z-23bf5bd7d719dd4d6eeb.pdf
- https://solidwp.com/blog/wordpress-vulnerability-report-february-19-2025/
- https://www.wordfence.com/blog/2025/02/wordfence-intelligence-weekly-wordpress-vulnerability-report-february-10-2025-to-february-16-2025/
