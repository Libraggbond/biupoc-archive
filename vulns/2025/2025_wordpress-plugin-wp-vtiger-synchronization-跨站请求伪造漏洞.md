---
title: WordPress plugin WP VTiger Synchronization 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: wordpress
product: WordPress
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cDR68IDyKqdl-9Ku1AV5i8JGHBx_Ixg_tKiXY4Q6a3yWbR8E-LFtIvdsO66PQHQKZNEjq7KJpsX713iyI_iNyNzZYxXY7s-TQAneTpCHyB4E1hjAE1o-ThT2c02UIA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-23455
- https://wpscan.com/vulnerability/a85cc81b-f869-4136-bee9-f22ca2dc0fc6/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/msstiger/wp-vtiger-synchronization-111-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/msstiger/vulnerability/wordpress-wp-vtiger-synchronization-plugin-1-1-1-csrf-to-stored-xss-vulnerability
- https://www.nsfocus.net/vulndb/128605
- https://cve.imfht.com/detail/CVE-2025-23455?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-23455
- https://access.redhat.com/security/cve/cve-2025-23455
- https://www.sentinelone.com/vulnerability-database/cve-2025-23455/
---

# WordPress plugin WP VTiger Synchronization 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cDR68IDyKqdl-9Ku1AV5i8JGHBx_Ixg_tKiXY4Q6a3yWbR8E-LFtIvdsO66PQHQKZNEjq7KJpsX713iyI_iNyNzZYxXY7s-TQAneTpCHyB4E1hjAE1o-ThT2c02UIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：WordPress
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP VTiger Synchronization 1.1.1版本及之前版本存在跨站请求伪造漏洞，该漏洞源于包含一个跨站请求伪造漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-23455
- https://wpscan.com/vulnerability/a85cc81b-f869-4136-bee9-f22ca2dc0fc6/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/msstiger/wp-vtiger-synchronization-111-cross-site-request-forgery-to-stored-cross-site-scripting
- https://patchstack.com/database/wordpress/plugin/msstiger/vulnerability/wordpress-wp-vtiger-synchronization-plugin-1-1-1-csrf-to-stored-xss-vulnerability
- https://www.nsfocus.net/vulndb/128605
- https://cve.imfht.com/detail/CVE-2025-23455?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-23455
- https://access.redhat.com/security/cve/cve-2025-23455
- https://www.sentinelone.com/vulnerability-database/cve-2025-23455/
