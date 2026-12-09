---
title: WordPress plugin azurecurve Shortcodes in Comments 代码注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2025-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I3U9EUYIryx6HGWWZiyprQ5cOYQlrSTIy7LFojzDTA5AF3ypM5zLIdJaoTfhmZMBsvllpYdqYnQDJimpIpcl_Kr5CJULzIp9rPnhBz9vxT8ak0kY5N0bKonJ-8Vl
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/azurecurve-shortcodes-in-comments/azurecurve-shortcodes-in-comments-202-unauthenticated-arbitrary-shortcode-execution
- https://www.cve.org/CVERecord?id=CVE-2025-2809
- https://www.sentinelone.com/vulnerability-database/cve-2025-2809/
- https://wpscan.com/vulnerability/f7a4fe3e-69b4-4747-89d7-970085664df5/
- https://vulnerability.circl.lu/search?vendor=azurecurve
- https://app.opencve.io/cve/CVE-2025-2809
- https://github.com/cisagov/vulnrichment/blob/develop/2025/2xxx/CVE-2025-2809.json
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/azurecurve-shortcodes-in-comments
- https://hackhalt.com/threat/cve-2025-2809/
---

# WordPress plugin azurecurve Shortcodes in Comments 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I3U9EUYIryx6HGWWZiyprQ5cOYQlrSTIy7LFojzDTA5AF3ypM5zLIdJaoTfhmZMBsvllpYdqYnQDJimpIpcl_Kr5CJULzIp9rPnhBz9vxT8ak0kY5N0bKonJ-8Vl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2025-04-13
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin azurecurve Shortcodes in Comments 2.0.2及之前版本存在代码注入漏洞，该漏洞源于短代码执行验证不足，可能导致任意短代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/azurecurve-shortcodes-in-comments/azurecurve-shortcodes-in-comments-202-unauthenticated-arbitrary-shortcode-execution
- https://www.cve.org/CVERecord?id=CVE-2025-2809
- https://www.sentinelone.com/vulnerability-database/cve-2025-2809/
- https://wpscan.com/vulnerability/f7a4fe3e-69b4-4747-89d7-970085664df5/
- https://vulnerability.circl.lu/search?vendor=azurecurve
- https://app.opencve.io/cve/CVE-2025-2809
- https://github.com/cisagov/vulnrichment/blob/develop/2025/2xxx/CVE-2025-2809.json
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/azurecurve-shortcodes-in-comments
- https://hackhalt.com/threat/cve-2025-2809/
