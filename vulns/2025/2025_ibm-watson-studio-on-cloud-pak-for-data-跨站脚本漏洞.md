---
title: IBM Watson Studio on Cloud Pak for Data 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Watson Studio on Cloud Pak for Data
published: '2025-08-29 21:24:11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fkP8xPCKuSk_d2cx641gB3q0e7YzZ9TgByjiXWPq96gIidHGQrH01rEP0zx38szH0K0ASGU-tDneOnWbm-OvDYYtlzYKGJ-L0PuYN5eyfsRiqg
references:
- https://www.ibm.com/support/pages/node/7246140
- https://nvd.nist.gov/vuln/detail/CVE-2025-33116
- https://stack.chaitin.com/vuldb/detail/c795f827-e0bf-4eae-b338-a0d8051f77c4
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-23075
- https://cve.imfht.com/product/Watson%20Studio%20on%20Cloud%20Pak%20for%20Data
- https://www.nsfocus.net/vulndb/126192
- https://access.redhat.com/security/cve/cve-2025-33116
- https://github.com/advisories/GHSA-r5jc-7228-5w32
---

# IBM Watson Studio on Cloud Pak for Data 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fkP8xPCKuSk_d2cx641gB3q0e7YzZ9TgByjiXWPq96gIidHGQrH01rEP0zx38szH0K0ASGU-tDneOnWbm-OvDYYtlzYKGJ-L0PuYN5eyfsRiqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Watson Studio on Cloud Pak for Data
- **收录日期**：2025-08-29 21:24:11
- **PoC 状态**：Not yet public

## 描述

IBM Watson Studio on Cloud Pak for Data是美国国际商业机器（IBM）公司的一个智慧型搜寻与文字分析平台。 IBM Watson Studio on Cloud Pak for Data 4.0版本和5.0版本存在跨站脚本漏洞，该漏洞源于允许嵌入任意JavaScript代码，可能导致凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/node/7246140
- https://nvd.nist.gov/vuln/detail/CVE-2025-33116
- https://stack.chaitin.com/vuldb/detail/c795f827-e0bf-4eae-b338-a0d8051f77c4
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-23075
- https://cve.imfht.com/product/Watson%20Studio%20on%20Cloud%20Pak%20for%20Data
- https://www.nsfocus.net/vulndb/126192
- https://access.redhat.com/security/cve/cve-2025-33116
- https://github.com/advisories/GHSA-r5jc-7228-5w32
