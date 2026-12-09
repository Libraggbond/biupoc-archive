---
title: IBM Rational Publishing Engine 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Gin
published: '2016-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mylW4YNTpglz8nRc_Poij6Dc3d80o2BUgPGE3b4pdIBtsRgoJkA4VbWwX3xgox5ainC9_dwFtA3pLhLm5v9mtiBz1qj7W2JQ8ut_evrCMsMUUQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2016-2914
- https://github.com/advisories/GHSA-w4wp-6qmf-wvch
- https://www.ibm.com/support/pages/security-bulletin-vulnerabilities-affect-document-builder-component-ibm-rational-publishing-engine-cve-2016-2912-cve-2016-2914
- https://cve.imfht.com/detail/CVE-2016-2914
- https://www.threatquarters.com/cves/CVE-2016-2914
- https://www.ibm.com/support/pages/security-bulletin-ibm-engineering-lifecycle-optimization-publishing-vulnerable-malicious-file-upload-cve-2021-39017-0
---

# IBM Rational Publishing Engine 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mylW4YNTpglz8nRc_Poij6Dc3d80o2BUgPGE3b4pdIBtsRgoJkA4VbWwX3xgox5ainC9_dwFtA3pLhLm5v9mtiBz1qj7W2JQ8ut_evrCMsMUUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Gin
- **收录日期**：2016-08-08
- **PoC 状态**：Not yet public

## 描述

IBM Rational Publishing Engine（又名RPENG）是美国IBM公司的一套文档发布自动化解决方案。该方案支持文件和报告自动生成、自定义模板等。Document Builder是其中的一个创建文档的模块。 IBM Rational Publishing Engine 2.0.1版本中的Document Builder存在任意文件上传漏洞。远程攻击者可借助指定的文件扩展名利用该漏洞上传文件，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2016-2914
- https://github.com/advisories/GHSA-w4wp-6qmf-wvch
- https://www.ibm.com/support/pages/security-bulletin-vulnerabilities-affect-document-builder-component-ibm-rational-publishing-engine-cve-2016-2912-cve-2016-2914
- https://cve.imfht.com/detail/CVE-2016-2914
- https://www.threatquarters.com/cves/CVE-2016-2914
- https://www.ibm.com/support/pages/security-bulletin-ibm-engineering-lifecycle-optimization-publishing-vulnerable-malicious-file-upload-cve-2021-39017-0
