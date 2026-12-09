---
title: Code-Projects Job Diary 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Code-Projects
published: '2025-07-16 00:07:13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VKdByLX26AJMbmgEIS43yAgW1kHWe4Mxu6enrmHbTb5s_6m252ZHQpkTIdhOLIuwh67rdfklTZ9xpInZ_A
references:
- https://github.com/yihaofuweng/cve/issues/18
- https://github.com/yihaofuweng/cve/issues/19
- https://github.com/advisories/GHSA-9qg7-g9pc-vr4c
- https://www.sentinelone.com/vulnerability-database/cve-2025-8921/
- https://access.redhat.com/security/cve/cve-2025-8921
- https://nvd.nist.gov/vuln/detail/CVE-2025-8923
- https://www.cvedetails.com/cve/CVE-2025-8923/
- https://www.tenable.com/cve/CVE-2025-7474
- https://www.cve.org/CVERecord?id=CVE-2025-8921
- https://www.redpacketsecurity.com/cve_alert_cve-2025-8923/
---

# Code-Projects Job Diary 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VKdByLX26AJMbmgEIS43yAgW1kHWe4Mxu6enrmHbTb5s_6m252ZHQpkTIdhOLIuwh67rdfklTZ9xpInZ_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Code-Projects
- **收录日期**：2025-07-16 00:07:13
- **PoC 状态**：Not yet public

## 描述

Code-Projects Job Diary是Code-Projects开源的一个工作日记软件。 Code-Projects Job Diary 1.0版本存在注入漏洞，该漏洞源于文件/view-details.php中参数job_id的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/18
- https://github.com/yihaofuweng/cve/issues/19
- https://github.com/advisories/GHSA-9qg7-g9pc-vr4c
- https://www.sentinelone.com/vulnerability-database/cve-2025-8921/
- https://access.redhat.com/security/cve/cve-2025-8921
- https://nvd.nist.gov/vuln/detail/CVE-2025-8923
- https://www.cvedetails.com/cve/CVE-2025-8923/
- https://www.tenable.com/cve/CVE-2025-7474
- https://www.cve.org/CVERecord?id=CVE-2025-8921
- https://www.redpacketsecurity.com/cve_alert_cve-2025-8923/
