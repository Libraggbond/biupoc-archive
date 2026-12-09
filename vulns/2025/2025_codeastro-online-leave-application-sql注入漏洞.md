---
title: CodeAstro Online Leave Application SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: CodeAstro Online Leave Application
published: '2025-10-02 00:25:58'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RWDIoPAoeOarnxl_AjSUYH_sRD91BrseAwxhTKDVZoC10rdsD0hkaU5XP2FHrIRvN1XABlZGI890bhtz2Tl8GTYKR5EY_PvrYUoG
references:
- https://github.com/yihaofuweng/cve/issues/39
- https://github.com/yihaofuweng/cve/issues/40
- https://nvd.nist.gov/vuln/detail/CVE-2025-11114
- https://www.cve.org/CVERecord?id=CVE-2025-11114
- https://vuldb.com/submit/662695
- https://vuldb.com/submit/662699
- https://euvd.enisa.europa.eu/enisa/EUVD-2025-31470
- https://www.vulmon.com/vulnerabilitydetails?qid=CVE-2025-11114
- https://access.redhat.com/security/cve/cve-2025-11113
- https://cve.imfht.com/detail/CVE-2025-11114?lang=en
---

# CodeAstro Online Leave Application SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RWDIoPAoeOarnxl_AjSUYH_sRD91BrseAwxhTKDVZoC10rdsD0hkaU5XP2FHrIRvN1XABlZGI890bhtz2Tl8GTYKR5EY_PvrYUoG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：CodeAstro Online Leave Application
- **收录日期**：2025-10-02 00:25:58
- **PoC 状态**：Not yet public

## 描述

CodeAstro Online Leave Application是CodeAstro公司的一个在线请假申请系统。 CodeAstro Online Leave Application 1.0版本存在SQL注入漏洞，该漏洞源于对文件/signup.php中参数city的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/39
- https://github.com/yihaofuweng/cve/issues/40
- https://nvd.nist.gov/vuln/detail/CVE-2025-11114
- https://www.cve.org/CVERecord?id=CVE-2025-11114
- https://vuldb.com/submit/662695
- https://vuldb.com/submit/662699
- https://euvd.enisa.europa.eu/enisa/EUVD-2025-31470
- https://www.vulmon.com/vulnerabilitydetails?qid=CVE-2025-11114
- https://access.redhat.com/security/cve/cve-2025-11113
- https://cve.imfht.com/detail/CVE-2025-11114?lang=en
