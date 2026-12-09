---
title: WordPress plugin Universal Analytics Injector 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: Universal Analytics Injector
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YJjFIzSY6gTM3BRn-fAET9KJ-rfAHl8v5T-OML1xhotR73HAKwcZMu9cHFGKfG6aeDF47mWIoH-QuPtj_lfua9MlJ_XoWP7DX_sVrrfdl3zJ7qWiD21p-BQzX_JwUKFeow
references:
- https://www.nsfocus.net/vulndb/128603
- https://cve.imfht.com/detail/CVE-2025-23483?lang=en
- https://patchstack.com/database/Wordpress/Plugin/universal-analytics-injector/vulnerability/wordpress-universal-analytics-injector-plugin-1-0-3-csrf-to-stored-xss-vulnerability
- https://github.com/advisories/GHSA-hxgp-2gjc-4fvw
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/universal-analytics-injector
- https://wpscan.com/vulnerability/05d3bd26-9407-4cba-bdd5-a5b1cd55b2ae/
- https://www.sentinelone.com/vulnerability-database/cve-2025-23483/
- https://www.cvedetails.com/cve/CVE-2025-23483/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4900
---

# WordPress plugin Universal Analytics Injector 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YJjFIzSY6gTM3BRn-fAET9KJ-rfAHl8v5T-OML1xhotR73HAKwcZMu9cHFGKfG6aeDF47mWIoH-QuPtj_lfua9MlJ_XoWP7DX_sVrrfdl3zJ7qWiD21p-BQzX_JwUKFeow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Universal Analytics Injector
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Universal Analytics Injector 1.0.3版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/128603
- https://cve.imfht.com/detail/CVE-2025-23483?lang=en
- https://patchstack.com/database/Wordpress/Plugin/universal-analytics-injector/vulnerability/wordpress-universal-analytics-injector-plugin-1-0-3-csrf-to-stored-xss-vulnerability
- https://github.com/advisories/GHSA-hxgp-2gjc-4fvw
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/universal-analytics-injector
- https://wpscan.com/vulnerability/05d3bd26-9407-4cba-bdd5-a5b1cd55b2ae/
- https://www.sentinelone.com/vulnerability-database/cve-2025-23483/
- https://www.cvedetails.com/cve/CVE-2025-23483/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-4900
