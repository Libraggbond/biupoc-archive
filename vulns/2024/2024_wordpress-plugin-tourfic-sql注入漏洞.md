---
title: WordPress plugin Tourfic SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2024-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EKODHm6MpMOyLHeIU3SuDfB5M_GxaHLq93vJH4tAMckO2pYB_89h5sQQjdlCtD3eDr0lz47gfCLf-Uo3fevvGgk
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12032
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tourfic/tourfic-ultimate-hotel-booking-travel-booking-apartment-booking-wordpress-plugin-woocommerce-booking-2153-authenticated-subscriber-sql-injection
- https://wpscan.com/vulnerability/24e782c2-d63c-4f4d-9127-e4117899cfc2/
- https://dbugs.ptsecurity.com/vulnerability/PT-2024-17412
- https://wpscan.com/plugin/tourfic/
---

# WordPress plugin Tourfic SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EKODHm6MpMOyLHeIU3SuDfB5M_GxaHLq93vJH4tAMckO2pYB_89h5sQQjdlCtD3eDr0lz47gfCLf-Uo3fevvGgk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2024-12-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Tourfic 2.15.3版本及之前版本存在SQL注入漏洞，该漏洞源于对用户提供的参数的转义不足，并且对现有 SQL 查询的准备不足。攻击者利用该漏洞可以从数据库中提取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12032
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tourfic/tourfic-ultimate-hotel-booking-travel-booking-apartment-booking-wordpress-plugin-woocommerce-booking-2153-authenticated-subscriber-sql-injection
- https://wpscan.com/vulnerability/24e782c2-d63c-4f4d-9127-e4117899cfc2/
- https://dbugs.ptsecurity.com/vulnerability/PT-2024-17412
- https://wpscan.com/plugin/tourfic/
