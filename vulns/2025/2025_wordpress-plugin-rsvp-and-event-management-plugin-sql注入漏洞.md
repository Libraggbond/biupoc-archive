---
title: WordPress plugin RSVP and Event Management Plugin SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: Gin
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DZ1IP_KUFV4HuRwBK7aeFNyI6hoacajWT_oAseKRhU3vSJSpyKlwANXlApTBO8EaIurb8QPKwBxvCUmjiTYqh9pL9toqmZecNo4DbkY713Oejklr
references:
- https://patchstack.com/database/wordpress/plugin/rsvp/vulnerability/wordpress-rsvp-and-event-management-plugin-2-7-14-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24683
- https://wpscan.com/vulnerability/4c221c71-837e-4052-bbc3-530e94b20326/
- https://cve.imfht.com/product/RSVP%20and%20Event%20Management%20Plugin
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/rsvp/rsvp-and-event-management-2716-unauthenticated-information-exposure
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-24683
- https://cve.imfht.com/detail/CVE-2025-24683
---

# WordPress plugin RSVP and Event Management Plugin SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DZ1IP_KUFV4HuRwBK7aeFNyI6hoacajWT_oAseKRhU3vSJSpyKlwANXlApTBO8EaIurb8QPKwBxvCUmjiTYqh9pL9toqmZecNo4DbkY713Oejklr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Gin
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin RSVP and Event Management Plugin 2.7.14版本及之前版本存在SQL注入漏洞，该漏洞源于SQL命令中所使用的特殊元素的中和不当，导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/rsvp/vulnerability/wordpress-rsvp-and-event-management-plugin-2-7-14-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-24683
- https://wpscan.com/vulnerability/4c221c71-837e-4052-bbc3-530e94b20326/
- https://cve.imfht.com/product/RSVP%20and%20Event%20Management%20Plugin
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/rsvp/rsvp-and-event-management-2716-unauthenticated-information-exposure
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-24683
- https://cve.imfht.com/detail/CVE-2025-24683
