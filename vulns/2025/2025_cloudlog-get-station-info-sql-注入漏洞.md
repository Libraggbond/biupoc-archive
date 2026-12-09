---
title: Cloudlog get_station_info SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: magicbug
product: Cloudlog
published: '2025-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-vWUiYqwnpFPhv4GaSrWN2OLtnjjBnewJaYDDj-iiSBK1q7YO_F-SIHZ_l4Fu5Pzbu0FYrNEu0-4Wt7Rv1XeEtzIfA
references:
- https://www.ddpoc.com/DVB-2025-8956.html
- https://avd.aliyun.com/detail?id=AVD-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-45999
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://www.cvedetails.com/cve/CVE-2024-45999/
- https://github.com/magicbug/Cloudlog
- https://cert.kenet.or.ke/cve-2024-48255-cloudlog-oqrs-php-sql-injection-vulnerability
- https://docs.devguard.org/vulnerability-database/CVE-2024-48255/
---

# Cloudlog get_station_info SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-vWUiYqwnpFPhv4GaSrWN2OLtnjjBnewJaYDDj-iiSBK1q7YO_F-SIHZ_l4Fu5Pzbu0FYrNEu0-4Wt7Rv1XeEtzIfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cloudlog
- **收录日期**：2025-03-12
- **PoC 状态**：Not yet public

## 描述

Cloudlog 是一个自托管的 PHP应用程序，可让您在任何地方记录您的业余无线电联系人。使用PHP和MySQL构建的基于Web的业余无线电记录应用程序支持从HF到微波的一般站记录任务,Cloudlog系统接口get_station_info未授权SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL 注入漏洞获取数据库中的信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8956.html
- https://avd.aliyun.com/detail?id=AVD-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-48255
- https://nvd.nist.gov/vuln/detail/CVE-2024-45999
- https://chiggerlor.substack.com/p/unauthenticated-sql-injection-in-9a3
- https://www.cvedetails.com/cve/CVE-2024-45999/
- https://github.com/magicbug/Cloudlog
- https://cert.kenet.or.ke/cve-2024-48255-cloudlog-oqrs-php-sql-injection-vulnerability
- https://docs.devguard.org/vulnerability-database/CVE-2024-48255/
