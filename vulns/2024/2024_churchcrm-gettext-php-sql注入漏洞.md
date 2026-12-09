---
title: ChurchCRM GetText.php SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: churchcrm
product: ChurchCRM
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/duU54fhR2b_Ay6Qx2izbdpfMd-99X5Uu5wQmSNqHHjIAi1VTubBg8KbSmceBdgLDey395j7eP-IbC4Q_wn4
references:
- https://grimthereaperteam.medium.com/churchcrm-4-4-5-sql-injection-at-gettext-php-64cecdaacce6
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-r2gf-5m64-8v39
- http://software.sonicwall.com/applications/ips/index.asp?ev=sig&sigid=20426
- https://www.sentinelone.com/vulnerability-database/cve-2026-39330/
- https://vuldb.com/vuln/220539
- https://vulmon.com/searchpage?q=churchcrm
- https://nvd.nist.gov/vuln/detail/CVE-2023-24684
- https://www.cve.org/CVERecord?id=CVE-2023-24684
- https://access.redhat.com/security/cve/cve-2023-24684
- https://zone.huoxian.cn/d/2866-day-churchcrm-cms-sql
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-2rh6-gr3h-83j9
---

# ChurchCRM GetText.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/duU54fhR2b_Ay6Qx2izbdpfMd-99X5Uu5wQmSNqHHjIAi1VTubBg8KbSmceBdgLDey395j7eP-IbC4Q_wn4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：ChurchCRM
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

ChurchCRM存在SQL注入漏洞。此漏洞是由于GetText.php对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://grimthereaperteam.medium.com/churchcrm-4-4-5-sql-injection-at-gettext-php-64cecdaacce6
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-r2gf-5m64-8v39
- http://software.sonicwall.com/applications/ips/index.asp?ev=sig&sigid=20426
- https://www.sentinelone.com/vulnerability-database/cve-2026-39330/
- https://vuldb.com/vuln/220539
- https://vulmon.com/searchpage?q=churchcrm
- https://nvd.nist.gov/vuln/detail/CVE-2023-24684
- https://www.cve.org/CVERecord?id=CVE-2023-24684
- https://access.redhat.com/security/cve/cve-2023-24684
- https://zone.huoxian.cn/d/2866-day-churchcrm-cms-sql
- https://github.com/ChurchCRM/CRM/security/advisories/GHSA-2rh6-gr3h-83j9
