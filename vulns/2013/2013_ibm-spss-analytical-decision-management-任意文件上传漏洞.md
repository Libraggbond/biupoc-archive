---
title: IBM SPSS Analytical Decision Management 任意文件上传漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: IBM SPSS Analytical Decision Management
published: '2013-09-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N8hs1WaiCRw27e17VukmBqJcXey7hEdt9XiCrnWnwfxoYfptfg7UbTjLCho40usjmDPyQBrtGb0b4auHnSROXb7pkjRWRnD_lBDwiOGw6O8p8mI3G2FpFBAbaQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4049
- https://github.com/advisories/GHSA-ccjv-cx2v-q4rv
- https://cve.imfht.com/detail/CVE-2013-4049
- https://www.threatquarters.com/cves/CVE-2013-4049
- https://cxsecurity.com/cveproduct/23180/spss_analytical_decision_management/
---

# IBM SPSS Analytical Decision Management 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N8hs1WaiCRw27e17VukmBqJcXey7hEdt9XiCrnWnwfxoYfptfg7UbTjLCho40usjmDPyQBrtGb0b4auHnSROXb7pkjRWRnD_lBDwiOGw6O8p8mI3G2FpFBAbaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：IBM SPSS Analytical Decision Management
- **收录日期**：2013-09-17
- **PoC 状态**：Not yet public

## 描述

IBM SPSS Analytical Decision Management是美国IBM公司的一套业务预测分析软件。该软件集成了预测工具和数学技术，用于解决数据获得和数据分析问题。 IBM SPSS Analytical Decision Management中存在任意文件上传漏洞。远程经过授权的攻击者可利用该漏洞上传含有恶意代码的JSP文件到系统任意位置，进而在系统上执行任意代码。以下版本受到影响：Analytical Decision Management 6.0，6.1，6.2，7.0。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4049
- https://github.com/advisories/GHSA-ccjv-cx2v-q4rv
- https://cve.imfht.com/detail/CVE-2013-4049
- https://www.threatquarters.com/cves/CVE-2013-4049
- https://cxsecurity.com/cveproduct/23180/spss_analytical_decision_management/
