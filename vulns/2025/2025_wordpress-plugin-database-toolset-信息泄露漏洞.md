---
title: WordPress plugin Database Toolset 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: wordpress
product: WordPress
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8KfAVJ0Ig3fLD5dhXOL6KLR-l7XS1iMyrDtiVAnOLDdYLg3DuX0G2pEOxAQ0fhsKw577NPOIAV_Sjp4K97DCkoc5PfyMXxSGfsAyXrGGIA
references:
- https://avd.aliyun.com/detail?id=AVD-2025-4222
- https://hackhalt.com/threat/cve-2025-4222/
- https://access.redhat.com/security/cve/cve-2025-4222
- https://www.wordfence.com/threat-intel/vulnerabilities/id/fa452a9a-9e26-41a1-8dea-4bafaf735bee
- https://patchstack.com/database/wordpress/plugin/database-toolset/vulnerability/wordpress-database-toolset-plugin-1-8-4-arbitrary-file-deletion-vulnerability
- https://wpscan.com/vulnerability/c7fc0077-000f-4024-aff6-ff0e3b9fab4d/
- https://github.com/advisories/GHSA-3jmr-84q9-rpjf
- https://plugins.trac.wordpress.org/browser/database-toolset/trunk/admin/class-database-toolset-backup.php
---

# WordPress plugin Database Toolset 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8KfAVJ0Ig3fLD5dhXOL6KLR-l7XS1iMyrDtiVAnOLDdYLg3DuX0G2pEOxAQ0fhsKw577NPOIAV_Sjp4K97DCkoc5PfyMXxSGfsAyXrGGIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：WordPress
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Database Toolset 1.8.4及之前版本存在信息泄露漏洞，该漏洞源于备份文件存储在公开可访问位置，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-4222
- https://hackhalt.com/threat/cve-2025-4222/
- https://access.redhat.com/security/cve/cve-2025-4222
- https://www.wordfence.com/threat-intel/vulnerabilities/id/fa452a9a-9e26-41a1-8dea-4bafaf735bee
- https://patchstack.com/database/wordpress/plugin/database-toolset/vulnerability/wordpress-database-toolset-plugin-1-8-4-arbitrary-file-deletion-vulnerability
- https://wpscan.com/vulnerability/c7fc0077-000f-4024-aff6-ff0e3b9fab4d/
- https://github.com/advisories/GHSA-3jmr-84q9-rpjf
- https://plugins.trac.wordpress.org/browser/database-toolset/trunk/admin/class-database-toolset-backup.php
