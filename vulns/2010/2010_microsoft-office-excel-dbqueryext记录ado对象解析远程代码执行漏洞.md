---
title: Microsoft Office Excel DBQueryExt记录ADO对象解析远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Office Excel
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7VWQQWkq4sNNcOqLZidUlB0KcjKixG9Mw9XGRxK_9dgKGl5fA0BKmOsRbxlCxQx5SFLMZvG0F1R5hi0ZKQhaSjaOTOM_tJ-Zng_tZOcGrs69wW7NAVTiqxP6A_VMX_V2rcOSp3RiWnO8
references:
- https://www.nsfocus.net/vulndb/15224
- https://nvd.nist.gov/vuln/detail/CVE-2010-1253
- https://www.zerodayinitiative.com/advisories/ZDI-10-103/
- https://cve.imfht.com/detail/CVE-2010-1253?lang=en
- https://www.cve.org/CVERecord?id=CVE-2010-1253
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=23827
- https://cve.imfht.com/detail/CVE-2010-1253
- https://www.snort.org/rule_docs/1-16657
---

# Microsoft Office Excel DBQueryExt记录ADO对象解析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7VWQQWkq4sNNcOqLZidUlB0KcjKixG9Mw9XGRxK_9dgKGl5fA0BKmOsRbxlCxQx5SFLMZvG0F1R5hi0ZKQhaSjaOTOM_tJ-Zng_tZOcGrs69wW7NAVTiqxP6A_VMX_V2rcOSp3RiWnO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Office Excel
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Microsoft Office Excel是Office套件中的电子表格工具。 Microsoft Office Excel在解析电子表格中的DBQueryExt记录时没有正确地检查其中的ADO字段，可能导致调用用户所控制的指针。用户受骗打开了恶意文件就可能触发这个漏洞，导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/15224
- https://nvd.nist.gov/vuln/detail/CVE-2010-1253
- https://www.zerodayinitiative.com/advisories/ZDI-10-103/
- https://cve.imfht.com/detail/CVE-2010-1253?lang=en
- https://www.cve.org/CVERecord?id=CVE-2010-1253
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=23827
- https://cve.imfht.com/detail/CVE-2010-1253
- https://www.snort.org/rule_docs/1-16657
