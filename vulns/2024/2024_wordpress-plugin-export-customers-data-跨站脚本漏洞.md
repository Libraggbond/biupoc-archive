---
title: WordPress plugin Export Customers Data 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rCZdevzZw3r6A7xZPvToDx_QCBcei_Xf2MAkmkGLIWXi3RpS5YkXPvKg28e1fBr7AgfMwjZs6153WqI_RSP0Na3zSvHWcV5bj1st9RhjR1pLHi8P
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12405
- https://www.wordfence.com/threat-intel/vulnerabilities/id/5fcf1947-b870-4f0d-b708-83a83fb4c8b0
- https://radar.offseq.com/threat/cve-2024-12405-cwe-79-improper-neutralization-of-i-ea001e9c
- https://solidwp.com/blog/wordpress-vulnerability-report-january-1-2025/
- https://www.cisa.gov/news-events/bulletins/sb24-365
- https://github.com/advisories/GHSA-h9wh-wf52-wfg7
- https://access.redhat.com/security/cve/cve-2024-12405
- https://plugins.trac.wordpress.org/browser/export-customers-data/trunk/export-customers-data.php
---

# WordPress plugin Export Customers Data 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rCZdevzZw3r6A7xZPvToDx_QCBcei_Xf2MAkmkGLIWXi3RpS5YkXPvKg28e1fBr7AgfMwjZs6153WqI_RSP0Na3zSvHWcV5bj1st9RhjR1pLHi8P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Export Customers Data 1.2.3版本及之前版本存在跨站脚本漏洞，该漏洞源于t参数包含一个反射型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12405
- https://www.wordfence.com/threat-intel/vulnerabilities/id/5fcf1947-b870-4f0d-b708-83a83fb4c8b0
- https://radar.offseq.com/threat/cve-2024-12405-cwe-79-improper-neutralization-of-i-ea001e9c
- https://solidwp.com/blog/wordpress-vulnerability-report-january-1-2025/
- https://www.cisa.gov/news-events/bulletins/sb24-365
- https://github.com/advisories/GHSA-h9wh-wf52-wfg7
- https://access.redhat.com/security/cve/cve-2024-12405
- https://plugins.trac.wordpress.org/browser/export-customers-data/trunk/export-customers-data.php
