---
title: CodeAstro Student Grading System SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: CodeAstro Student Grading System
published: '2025-10-02 00:25:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lr9vP5Mhm9_t7ayf9_1ujBV5_BxUTQwKBI_w2bR2GeoO-__sRiE6SCdGNVqaupGMiNBmp4zjl-RUVkomPhXZGxroZ4I20g8Xpw
references:
- https://vuldb.com/?submit.545894
- https://nvd.nist.gov/vuln/detail/CVE-2025-11118
- https://www.cve.org/CVERecord?id=CVE-2025-11118
- https://access.redhat.com/security/cve/cve-2025-3205
- https://nvd.nist.gov/vuln/detail/CVE-2025-3205
- https://vuldb.com/vuln/326199
- https://github.com/advisories/GHSA-hq2j-69vq-qghc
- https://www.knowsafe.com/ti/info/0/1000747
- https://www.sxxdckj.com/cms/a/Student-Grading-System-SQL-zhu-ru-lou-dong-CNVD-2022-44234.html
- https://vuldb.com/submit/663115
- https://www.vulmon.com/searchpage?q=Codeastro%20Student%20Grading%20System
---

# CodeAstro Student Grading System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lr9vP5Mhm9_t7ayf9_1ujBV5_BxUTQwKBI_w2bR2GeoO-__sRiE6SCdGNVqaupGMiNBmp4zjl-RUVkomPhXZGxroZ4I20g8Xpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CodeAstro Student Grading System
- **收录日期**：2025-10-02 00:25:57
- **PoC 状态**：Not yet public

## 描述

CodeAstro Student Grading System是CodeAstro公司的一个学生评分系统。 CodeAstro Student Grading System 1.0版本存在SQL注入漏洞，该漏洞源于对文件/adminLogin.php中参数staffId的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vuldb.com/?submit.545894
- https://nvd.nist.gov/vuln/detail/CVE-2025-11118
- https://www.cve.org/CVERecord?id=CVE-2025-11118
- https://access.redhat.com/security/cve/cve-2025-3205
- https://nvd.nist.gov/vuln/detail/CVE-2025-3205
- https://vuldb.com/vuln/326199
- https://github.com/advisories/GHSA-hq2j-69vq-qghc
- https://www.knowsafe.com/ti/info/0/1000747
- https://www.sxxdckj.com/cms/a/Student-Grading-System-SQL-zhu-ru-lou-dong-CNVD-2022-44234.html
- https://vuldb.com/submit/663115
- https://www.vulmon.com/searchpage?q=Codeastro%20Student%20Grading%20System
