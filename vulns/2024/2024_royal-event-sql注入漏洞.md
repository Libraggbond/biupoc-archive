---
title: Royal Event SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: event_management_system_project
product: Royal Event
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WseW5plO84AvziJrxz5dJf__gtoOeyNf0rZn4oJ7W0D5qwy40j4Em1N4SYoliCWosy_1IA
references:
- http://packetstormsecurity.com/files/167123/Royal-Event-Management-System-1.0-SQL-Injection.html
- https://github.com/erengozaydin/Royal-Event-Management-System-todate-SQL-Injection-Authenticated
- https://github.com/advisories/GHSA-r54g-jm5f-4gvj
- https://www.sourcecodester.com/php/15238/event-management-system-project-php-source-code.html
- https://www.sourcecodester.com/sites/default/files/download/oretnom23/Royal%20Event.zip
- https://nvd.nist.gov/vuln/detail/CVE-2022-28080
- https://cvefeed.io/vuln/detail/CVE-2022-28080
- https://cve.imfht.com/poc_detail/39041619d399513b4a6abbad275948423fdbaad2?lang=en
- https://www.exploit-db.com/exploits/50934
- https://www.exploit-db.com/raw/50934
- https://app.opencve.io/cve/?product=event_management_system&vendor=event_management_system_project
---

# Royal Event SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WseW5plO84AvziJrxz5dJf__gtoOeyNf0rZn4oJ7W0D5qwy40j4Em1N4SYoliCWosy_1IA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Royal Event
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

Royal Event存在SQL注入漏洞。此漏洞是由于应用程序对参数值校验不充分导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://packetstormsecurity.com/files/167123/Royal-Event-Management-System-1.0-SQL-Injection.html
- https://github.com/erengozaydin/Royal-Event-Management-System-todate-SQL-Injection-Authenticated
- https://github.com/advisories/GHSA-r54g-jm5f-4gvj
- https://www.sourcecodester.com/php/15238/event-management-system-project-php-source-code.html
- https://www.sourcecodester.com/sites/default/files/download/oretnom23/Royal%20Event.zip
- https://nvd.nist.gov/vuln/detail/CVE-2022-28080
- https://cvefeed.io/vuln/detail/CVE-2022-28080
- https://cve.imfht.com/poc_detail/39041619d399513b4a6abbad275948423fdbaad2?lang=en
- https://www.exploit-db.com/exploits/50934
- https://www.exploit-db.com/raw/50934
- https://app.opencve.io/cve/?product=event_management_system&vendor=event_management_system_project
