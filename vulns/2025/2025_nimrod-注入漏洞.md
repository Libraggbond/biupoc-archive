---
title: nimrod 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: nimrod
published: '2025-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nxOqifj_T7hLun1cVU_8M4nR2VcW3rL19E_hnjECyXmtononmvm9UZBGTB8
references:
- https://www.knowsafe.com/ti/info/0/995146
- https://cve.imfht.com/intel/385073?lang=en
- https://github.com/buluorifu/Vulnerability-recurrence/blob/main/Refer/Nimrod-SQL.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-3323
- https://www.cvedetails.com/version/1919663/Godcheese-Nimrod-0.8.html
- https://access.redhat.com/security/cve/cve-2025-3323
- https://www.cve.org/CVERecord?id=CVE-2025-3323
- https://vuldb.com/submit/551863
---

# nimrod 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nxOqifj_T7hLun1cVU_8M4nR2VcW3rL19E_hnjECyXmtononmvm9UZBGTB8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：nimrod
- **收录日期**：2025-04-10
- **PoC 状态**：Not yet public

## 描述

nimrod是godcheese个人开发者的一个基于 Spring Boot 构建的 Java Web 平台企业级单体应用快速开发框架。 nimrod 0.8版本存在注入漏洞，该漏洞源于对参数Name的错误操作会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/995146
- https://cve.imfht.com/intel/385073?lang=en
- https://github.com/buluorifu/Vulnerability-recurrence/blob/main/Refer/Nimrod-SQL.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-3323
- https://www.cvedetails.com/version/1919663/Godcheese-Nimrod-0.8.html
- https://access.redhat.com/security/cve/cve-2025-3323
- https://www.cve.org/CVERecord?id=CVE-2025-3323
- https://vuldb.com/submit/551863
