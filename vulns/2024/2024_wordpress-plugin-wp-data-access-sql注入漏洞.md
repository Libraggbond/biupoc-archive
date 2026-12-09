---
title: WordPress plugin WP Data Access SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xkpH9gGBdlA6k_UWdPNyujwkdTd20hONIxhwhmEqad_gv60txnxEuYAbtTHZ-nIXxppsfh-ehsxUQgDdZVW58Lz6eSOfVA
references:
- https://www.knowsafe.com/ti/info/0/992115
- https://avd.aliyun.com/detail?id=AVD-2024-12428
- https://patchstack.com/database/wordpress/plugin/wp-data-access/vulnerability/wordpress-wp-data-access-plugin-5-5-22-unauthenticated-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2024-12428
- https://github.com/advisories/GHSA-6j3v-c2g4-6qqf
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-data-access/wp-data-access-431-admin-sql-injection
- https://plugins.trac.wordpress.org/changeset/3210150/wp-data-access/tags/5.5.23/WPDataAccess/Data_Tables/WPDA_Data_Tables.php?old=3206494&old_path=wp-data-access%2Ftags%2F5.5.22%2FWPDataAccess%2FData_Tables%2FWPDA_Data_Tables.php
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-data-access-sql-injection-4-3-1/
---

# WordPress plugin WP Data Access SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xkpH9gGBdlA6k_UWdPNyujwkdTd20hONIxhwhmEqad_gv60txnxEuYAbtTHZ-nIXxppsfh-ehsxUQgDdZVW58Lz6eSOfVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP Data Access 5.5.22及之前版本存在SQL注入漏洞，该漏洞源于对用户提供的参数转义不足以及对现有SQL查询准备不足，这导致未经身份验证的攻击者可以从数据库中提取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/992115
- https://avd.aliyun.com/detail?id=AVD-2024-12428
- https://patchstack.com/database/wordpress/plugin/wp-data-access/vulnerability/wordpress-wp-data-access-plugin-5-5-22-unauthenticated-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2024-12428
- https://github.com/advisories/GHSA-6j3v-c2g4-6qqf
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-data-access/wp-data-access-431-admin-sql-injection
- https://plugins.trac.wordpress.org/changeset/3210150/wp-data-access/tags/5.5.23/WPDataAccess/Data_Tables/WPDA_Data_Tables.php?old=3206494&old_path=wp-data-access%2Ftags%2F5.5.22%2FWPDataAccess%2FData_Tables%2FWPDA_Data_Tables.php
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-data-access-sql-injection-4-3-1/
