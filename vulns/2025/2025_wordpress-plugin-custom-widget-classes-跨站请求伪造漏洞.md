---
title: WordPress plugin Custom Widget Classes 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CpMrKJJDP1Y_JS3RnXDbIGAfBUpGFX0GdSWWJ_UrHY2-OgOULMsYhMMiMFUNNDal2y7aGKD5lUnJG8LdbbPmyhicxWpDLQQu4xbZFmLxICgAWDFdtPtV47ap
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-23844
- https://www.sentinelone.com/vulnerability-database/cve-2025-23844/
- https://patchstack.com/database/wordpress/plugin/custom-widget-classes/vulnerability/wordpress-custom-widget-classes-plugin-1-1-csrf-to-stored-xss-vulnerability
- https://wpscan.com/vulnerability/07c6864a-850c-471d-804e-5d2f628aa44b/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/custom-widget-classes/custom-widget-classes-11-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-23844
- https://cve.imfht.com/detail/CVE-2025-23844
---

# WordPress plugin Custom Widget Classes 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CpMrKJJDP1Y_JS3RnXDbIGAfBUpGFX0GdSWWJ_UrHY2-OgOULMsYhMMiMFUNNDal2y7aGKD5lUnJG8LdbbPmyhicxWpDLQQu4xbZFmLxICgAWDFdtPtV47ap) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Custom Widget Classes 1.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-23844
- https://www.sentinelone.com/vulnerability-database/cve-2025-23844/
- https://patchstack.com/database/wordpress/plugin/custom-widget-classes/vulnerability/wordpress-custom-widget-classes-plugin-1-1-csrf-to-stored-xss-vulnerability
- https://wpscan.com/vulnerability/07c6864a-850c-471d-804e-5d2f628aa44b/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/custom-widget-classes/custom-widget-classes-11-cross-site-request-forgery-to-stored-cross-site-scripting
- https://www.cve.org/CVERecord?id=CVE-2025-23844
- https://cve.imfht.com/detail/CVE-2025-23844
