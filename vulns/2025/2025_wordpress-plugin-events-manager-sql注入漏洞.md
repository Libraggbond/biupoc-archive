---
title: WordPress plugin Events Manager SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2025-07-13 00:27:12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f5PnHnLyTlNuj_togcB7IZnqzlbJyXbzTd3YYUN1hFE9ar_Wm3d9kuiTfU7u8Uiee4l4o6bVQYEqP5gJXfk4pEqXUZIFWEka
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/events-manager/events-manager-703-unauthenticated-sql-injection-via-orderby-parameter
- https://patchstack.com/database/wordpress/plugin/events-manager/vulnerability/wordpress-events-manager-calendar-bookings-tickets-and-more-plugin-6-6-3-unauthenticated-sql-injection-via-event-status-parameter-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-6970
- https://wpscan.com/vulnerability/a0124b2a-0e64-443a-aa7d-d51d25c87a84/
- https://github.com/RandomRobbieBF/CVE-2025-6970
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-events-manager-extended-admin-php-sql-injection-3-1-2/
- https://wpscan.com/plugin/events-manager/
---

# WordPress plugin Events Manager SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f5PnHnLyTlNuj_togcB7IZnqzlbJyXbzTd3YYUN1hFE9ar_Wm3d9kuiTfU7u8Uiee4l4o6bVQYEqP5gJXfk4pEqXUZIFWEka) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2025-07-13 00:27:12
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Events Manager 7.0.3及之前版本存在SQL注入漏洞，该漏洞源于orderby参数转义不足，可能导致基于时间的SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/events-manager/events-manager-703-unauthenticated-sql-injection-via-orderby-parameter
- https://patchstack.com/database/wordpress/plugin/events-manager/vulnerability/wordpress-events-manager-calendar-bookings-tickets-and-more-plugin-6-6-3-unauthenticated-sql-injection-via-event-status-parameter-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-6970
- https://wpscan.com/vulnerability/a0124b2a-0e64-443a-aa7d-d51d25c87a84/
- https://github.com/RandomRobbieBF/CVE-2025-6970
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-events-manager-extended-admin-php-sql-injection-3-1-2/
- https://wpscan.com/plugin/events-manager/
