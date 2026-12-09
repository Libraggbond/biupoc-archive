---
title: Code-Projects Project Monitoring System SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Code Projects Project Monitoring System
published: '2025-10-14 01:03:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/js8bGe96ljX1z_iHJ0yN0YLbfdxG6KcoCkRn70UmjzMVUr2WihTf5-vBRA8jv8TAMpAS4VzsSIO2Vt6lswHJxyzz5wM9cHej7RDp
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-11585
- https://cve.circl.lu/vuln/cve-2025-11585
- https://www.sentinelone.com/vulnerability-database/cve-2025-11585/
- https://access.redhat.com/security/cve/cve-2025-11074
- https://www.sentinelone.com/vulnerability-database/cve-2025-11074/
- https://vuldb.com/submit/671506
- https://stack.watch/vuln/CVE-2025-11074/
- https://osv.dev/vulnerability/CVE-2025-11074
---

# Code-Projects Project Monitoring System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/js8bGe96ljX1z_iHJ0yN0YLbfdxG6KcoCkRn70UmjzMVUr2WihTf5-vBRA8jv8TAMpAS4VzsSIO2Vt6lswHJxyzz5wM9cHej7RDp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Code Projects Project Monitoring System
- **收录日期**：2025-10-14 01:03:23
- **PoC 状态**：Not yet public

## 描述

Code-Projects Project Monitoring System是Code-Projects开源的一个项目监控系统。 Code-Projects Project Monitoring System 1.0版本存在SQL注入漏洞，该漏洞源于对文件/useredit.php中参数uid的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-11585
- https://cve.circl.lu/vuln/cve-2025-11585
- https://www.sentinelone.com/vulnerability-database/cve-2025-11585/
- https://access.redhat.com/security/cve/cve-2025-11074
- https://www.sentinelone.com/vulnerability-database/cve-2025-11074/
- https://vuldb.com/submit/671506
- https://stack.watch/vuln/CVE-2025-11074/
- https://osv.dev/vulnerability/CVE-2025-11074
