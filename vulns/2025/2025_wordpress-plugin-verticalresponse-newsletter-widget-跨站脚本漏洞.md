---
title: WordPress plugin VerticalResponse Newsletter Widget 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nBA9HRTpHkikdPGI73eMD5ysQYdJIjPPId9wdkvfUF2F0qqCmzHh09XN6grQjlWJ_hTMAzF788ilTJt1UaxgfGynvQg5-WQhEgbOF-8bPpDlFSwGDpxQsU9o310v9y01Yg
references:
- https://www.nsfocus.net/vulndb/124254
- https://cve.imfht.com/product/VerticalResponse%20Newsletter%20Widget
- https://cve.imfht.com/detail/CVE-2025-4172
- https://wpscan.com/vulnerability/f5ab97cb-7825-4004-bef3-37764844664c/
- https://nvd.nist.gov/vuln/detail/CVE-2025-4172
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/vertical-response-newsletter-widget/verticalresponse-newsletter-widget-16-authenticated-contributor-stored-cross-site-scripting
- https://access.redhat.com/security/cve/cve-2025-4172
- https://hackhalt.com/threat/cve-2025-4172/
- https://avd.aquasec.com/nvd/2025/cve-2025-4172/
- https://solidwp.com/blog/wordpress-vulnerability-report-may-7-2025/
---

# WordPress plugin VerticalResponse Newsletter Widget 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nBA9HRTpHkikdPGI73eMD5ysQYdJIjPPId9wdkvfUF2F0qqCmzHh09XN6grQjlWJ_hTMAzF788ilTJt1UaxgfGynvQg5-WQhEgbOF-8bPpDlFSwGDpxQsU9o310v9y01Yg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin VerticalResponse Newsletter Widget 1.6及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/124254
- https://cve.imfht.com/product/VerticalResponse%20Newsletter%20Widget
- https://cve.imfht.com/detail/CVE-2025-4172
- https://wpscan.com/vulnerability/f5ab97cb-7825-4004-bef3-37764844664c/
- https://nvd.nist.gov/vuln/detail/CVE-2025-4172
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/vertical-response-newsletter-widget/verticalresponse-newsletter-widget-16-authenticated-contributor-stored-cross-site-scripting
- https://access.redhat.com/security/cve/cve-2025-4172
- https://hackhalt.com/threat/cve-2025-4172/
- https://avd.aquasec.com/nvd/2025/cve-2025-4172/
- https://solidwp.com/blog/wordpress-vulnerability-report-may-7-2025/
