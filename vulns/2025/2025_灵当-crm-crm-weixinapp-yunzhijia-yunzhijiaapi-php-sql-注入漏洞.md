---
title: 灵当 CRM /crm/WeiXinApp/yunzhijia/yunzhijiaApi.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 灵当
product: 灵当CRM
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r5jXVAXu2G8oSFqf9ndahNm1g8puqXWbzBb79pnWwTcM1bwgEM1elThExzvfXuFzdV6jD-E3JQoUKA7eN-PTVU25FJp9ZYnCLnKfZTiGzWvwNV1P2Pg
references:
- https://blog.csdn.net/weixin_65311462/article/details/142532387
- https://nvd.nist.gov/vuln/detail/CVE-2025-8345
- https://github.com/advisories/GHSA-4692-rqch-8m26
- https://www.cvedetails.com/cve/CVE-2025-8345/
- https://radar.offseq.com/threat/cve-2025-8345-sql-injection-in-shanghai-lingdang-i-0c52a08d
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-31468
- https://cn-sec.com/archives/3184395.html
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
---

# 灵当 CRM /crm/WeiXinApp/yunzhijia/yunzhijiaApi.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r5jXVAXu2G8oSFqf9ndahNm1g8puqXWbzBb79pnWwTcM1bwgEM1elThExzvfXuFzdV6jD-E3JQoUKA7eN-PTVU25FJp9ZYnCLnKfZTiGzWvwNV1P2Pg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：灵当CRM
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

灵当CRM系统接口yunzhijiaApi.php存在sql注入，允许攻击者通过恶意构造的sql语句操控数据库，从而导致数据泄露、篡改或破坏，严重威胁系统安全

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_65311462/article/details/142532387
- https://nvd.nist.gov/vuln/detail/CVE-2025-8345
- https://github.com/advisories/GHSA-4692-rqch-8m26
- https://www.cvedetails.com/cve/CVE-2025-8345/
- https://radar.offseq.com/threat/cve-2025-8345-sql-injection-in-shanghai-lingdang-i-0c52a08d
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-31468
- https://cn-sec.com/archives/3184395.html
- https://wiki.shikangsi.com/post/share/4d05b8c3-5464-48f3-bb14-a852b6e70abc
