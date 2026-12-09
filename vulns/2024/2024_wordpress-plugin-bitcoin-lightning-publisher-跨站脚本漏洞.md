---
title: WordPress plugin Bitcoin Lightning Publisher 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RHKnx6WTHA2oC-_reVNztjglUuX0M8Ed7_9b7uU73GtlOL4x4T8iUmcYDxnOf-GIiYkqAstUTsJk9R_r7Gs0qZebkL_3aO413brgQb6PyNzoLtZQFjgz
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12100
- https://patchstack.com/database/wordpress/plugin/bitcoin-lightning-publisher/vulnerabilities
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/bitcoin-lightning-publisher/bitcoin-lightning-publisher-for-wordpress-141-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/bitcoin-lightning-publisher/vulnerability/wordpress-bitcoin-lightning-publisher-plugin-1-4-1-reflected-cross-site-scripting-vulnerability
- https://github.com/advisories/GHSA-p35g-9pgw-wv8f
- https://solidwp.com/blog/wordpress-vulnerability-report-january-1-2025/
- https://www.wordfence.com/blog/2025/01/wordfence-intelligence-weekly-wordpress-vulnerability-report-december-16-2024-to-january-5-2025/
---

# WordPress plugin Bitcoin Lightning Publisher 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RHKnx6WTHA2oC-_reVNztjglUuX0M8Ed7_9b7uU73GtlOL4x4T8iUmcYDxnOf-GIiYkqAstUTsJk9R_r7Gs0qZebkL_3aO413brgQb6PyNzoLtZQFjgz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Bitcoin Lightning Publisher 1.4.1版本及之前版本存在跨站脚本漏洞，该漏洞源于未对 URL 进行适当的转义。攻击者利用该漏洞可以在页面中注入任意 Web 脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12100
- https://patchstack.com/database/wordpress/plugin/bitcoin-lightning-publisher/vulnerabilities
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/bitcoin-lightning-publisher/bitcoin-lightning-publisher-for-wordpress-141-reflected-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/bitcoin-lightning-publisher/vulnerability/wordpress-bitcoin-lightning-publisher-plugin-1-4-1-reflected-cross-site-scripting-vulnerability
- https://github.com/advisories/GHSA-p35g-9pgw-wv8f
- https://solidwp.com/blog/wordpress-vulnerability-report-january-1-2025/
- https://www.wordfence.com/blog/2025/01/wordfence-intelligence-weekly-wordpress-vulnerability-report-december-16-2024-to-january-5-2025/
