---
title: WordPress plugin CRM Perks 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CE3eF29xSRr2gjf0HHVHYrKah6wucruPezVvSH8KksAlYAaH7o2X3_TRPoHYqmQasKylSpep-yynz35vthGHVR8D-tBkkhdb
references:
- https://www.nsfocus.net/vulndb/113802
- https://cve.imfht.com/detail/CVE-2024-12443
- https://patchstack.com/database/wordpress/plugin/support-x/vulnerability/wordpress-crm-perks-plugin-1-1-5-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/56cb8480-1791-4990-8fc7-2cb98a10c207/
- https://www.nsfocus.net/vulndb/94166
- https://cve.imfht.com/detail/CVE-2024-30446
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/support-x/crm-perks-117-reflected-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-30446
- https://patchstack.com/database/wordpress/plugin/crm-perks-forms/vulnerability/wordpress-crm-perks-forms-plugin-1-1-0-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-24558/
---

# WordPress plugin CRM Perks 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CE3eF29xSRr2gjf0HHVHYrKah6wucruPezVvSH8KksAlYAaH7o2X3_TRPoHYqmQasKylSpep-yynz35vthGHVR8D-tBkkhdb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-12-19
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin CRM Perks 1.1.6版本及之前版本存在跨站脚本漏洞，该漏洞源于crm-perks-tickets函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/113802
- https://cve.imfht.com/detail/CVE-2024-12443
- https://patchstack.com/database/wordpress/plugin/support-x/vulnerability/wordpress-crm-perks-plugin-1-1-5-reflected-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/56cb8480-1791-4990-8fc7-2cb98a10c207/
- https://www.nsfocus.net/vulndb/94166
- https://cve.imfht.com/detail/CVE-2024-30446
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/support-x/crm-perks-117-reflected-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-30446
- https://patchstack.com/database/wordpress/plugin/crm-perks-forms/vulnerability/wordpress-crm-perks-forms-plugin-1-1-0-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-24558/
