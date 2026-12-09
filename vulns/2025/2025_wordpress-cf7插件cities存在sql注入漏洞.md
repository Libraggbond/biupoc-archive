---
title: WordPress CF7插件cities存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2025-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/87Oy4OQyMsRgiRvcHqTt9Lq0DsWx61QEk1PfLTa0pLFwsFzKR5jdKQKrYlqiklUFWbc-f3Oue00m4cyGpm12oUpfwnVHZv6-GQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WordPress/WordPress-Dropdown-CF7%E6%8F%92%E4%BB%B6%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-3495).md
- https://avd.aliyun.com/detail?id=AVD-2024-3495
- https://blog.csdn.net/Libao657/article/details/144740157
- https://www.ddpoc.com/DVB-2025-8991.html
- https://patchstack.com/database/wordpress/plugin/country-state-city-auto-dropdown/vulnerability/wordpress-country-state-city-dropdown-cf7-plugin-2-7-2-unauthenticated-sql-injection-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-country-state-city-dropdown-cf7-sql-injection-2-7-2/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/country-state-city-auto-dropdown/country-state-city-dropdown-cf7-271-missing-authorization
---

# WordPress CF7插件cities存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/87Oy4OQyMsRgiRvcHqTt9Lq0DsWx61QEk1PfLTa0pLFwsFzKR5jdKQKrYlqiklUFWbc-f3Oue00m4cyGpm12oUpfwnVHZv6-GQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2025-03-20
- **PoC 状态**：Not yet public

## 描述

wordpress是一种自由和开放源代码的内容管理系统，基于php和mysql，使用wordpress，用户可以很容易地创建和维护个人或商业网站、博客、电子商务网站或应用程序，而无需深入了解编程语言或数据库管理。WordPressCF7插件cities存在SQL注入漏洞，可通过该漏洞获取数据据库权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WordPress/WordPress-Dropdown-CF7%E6%8F%92%E4%BB%B6%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2024-3495).md
- https://avd.aliyun.com/detail?id=AVD-2024-3495
- https://blog.csdn.net/Libao657/article/details/144740157
- https://www.ddpoc.com/DVB-2025-8991.html
- https://patchstack.com/database/wordpress/plugin/country-state-city-auto-dropdown/vulnerability/wordpress-country-state-city-dropdown-cf7-plugin-2-7-2-unauthenticated-sql-injection-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-country-state-city-dropdown-cf7-sql-injection-2-7-2/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/country-state-city-auto-dropdown/country-state-city-dropdown-cf7-271-missing-authorization
