---
title: WordPress plugin Booking Calendar WpDevArt SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: wordpress
product: Booking Calendar
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oChyIoxv371m4d535KX_3GhPsY8ppEfYCSwnfR7RDWC9Z1xwntwscnCvryS6Ar5w3GqOp0ehHOtnfBJ6LHrJpqWFnpwHn0TU07WuOREhVNuoZ6c
references:
- https://avd.aliyun.com/detail?id=AVD-2026-32358
- https://avd.aliyun.com/detail?id=AVD-2025-14383
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/booking-calendar/booking-calendar-wpdevart-3219-authenticated-contributor-sql-injection
- https://vuldb.com/zh/vuln/253168
- https://patchstack.com/database/wordpress/plugin/advanced-booking-calendar/vulnerability/wordpress-booking-calendar-wpdevart-plugin-3-2-11-authenticated-sql-injection-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-booking-calendar-sql-injection-8-4-4/
- https://www.exploit-db.com/exploits/40189
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/booking-calendar/booking-calendar-wpdevart-3211-authenticated-admin-sql-injection
- https://www.sentinelone.com/vulnerability-database/cve-2024-1207/
- https://wpscan.com/vulnerability/15039f4d-e258-4470-a196-0047918962c2/
- https://github.com/advisories/GHSA-cq77-jhpm-mjmj
- https://nvd.nist.gov/vuln/detail/CVE-2024-10856
- https://www.pluginvulnerabilities.com/2024/02/12/sql-injection-vulnerability-in-booking-calendar/
---

# WordPress plugin Booking Calendar WpDevArt SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oChyIoxv371m4d535KX_3GhPsY8ppEfYCSwnfR7RDWC9Z1xwntwscnCvryS6Ar5w3GqOp0ehHOtnfBJ6LHrJpqWFnpwHn0TU07WuOREhVNuoZ6c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Booking Calendar
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Booking Calendar WpDevArt 3.2.19版本及之前版本存在SQL注入漏洞，该漏洞源于对用户提供的参数转义不足，且对现有 SQL 查询准备不足。攻击者利用该漏洞可以从数据库中提取敏感信息（例如密码）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-32358
- https://avd.aliyun.com/detail?id=AVD-2025-14383
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/booking-calendar/booking-calendar-wpdevart-3219-authenticated-contributor-sql-injection
- https://vuldb.com/zh/vuln/253168
- https://patchstack.com/database/wordpress/plugin/advanced-booking-calendar/vulnerability/wordpress-booking-calendar-wpdevart-plugin-3-2-11-authenticated-sql-injection-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-booking-calendar-sql-injection-8-4-4/
- https://www.exploit-db.com/exploits/40189
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/booking-calendar/booking-calendar-wpdevart-3211-authenticated-admin-sql-injection
- https://www.sentinelone.com/vulnerability-database/cve-2024-1207/
- https://wpscan.com/vulnerability/15039f4d-e258-4470-a196-0047918962c2/
- https://github.com/advisories/GHSA-cq77-jhpm-mjmj
- https://nvd.nist.gov/vuln/detail/CVE-2024-10856
- https://www.pluginvulnerabilities.com/2024/02/12/sql-injection-vulnerability-in-booking-calendar/
