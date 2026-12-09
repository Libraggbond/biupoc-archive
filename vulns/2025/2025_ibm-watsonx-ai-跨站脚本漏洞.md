---
title: IBM watsonx.ai 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM watsonx.ai
published: '2025-01-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rP7P3vTMc4AyT0faQXG2m7N3hJC1CRGbIxqMHE_B-hbpUKf-YCT4ZgSyK5sVsO_7sHvXJshKQiKsPm_r
references:
- https://www.ibm.com/support/pages/security-bulletin-ibm-watsonxai-ibm-cloud-pak-data-vulnerable-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-49785
- https://github.com/advisories/GHSA-xgx6-9f99-6ww5
- https://advisory.eventussecurity.com/advisory/ibm-watsonx-ai-vulnerability-exposes-users-to-javascript-injection-attacks/
- https://gbhackers.com/ibm-watsonx-ai-vulnerability/
- https://cert.kenet.or.ke/cve-2024-49785-ibm-watsonxai-cross-site-scripting-xss
- https://vuldb.com/vuln/291273
---

# IBM watsonx.ai 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rP7P3vTMc4AyT0faQXG2m7N3hJC1CRGbIxqMHE_B-hbpUKf-YCT4ZgSyK5sVsO_7sHvXJshKQiKsPm_r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM watsonx.ai
- **收录日期**：2025-01-14
- **PoC 状态**：Not yet public

## 描述

IBM watsonx.ai是美国国际商业机器（IBM）公司的一个库。允许在 IBM Cloud 和 IBM Cloud for Data 上使用 watsonx.ai 服务。 IBM watsonx.ai 1.1版本至2.0.3版本和IBM watsonx.ai on Cloud Pak for Data 4.8版本至5.0.3版本存在跨站脚本漏洞。攻击者利用该漏洞可以在 Web UI 中嵌入任意 JavaScript 代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/security-bulletin-ibm-watsonxai-ibm-cloud-pak-data-vulnerable-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-49785
- https://github.com/advisories/GHSA-xgx6-9f99-6ww5
- https://advisory.eventussecurity.com/advisory/ibm-watsonx-ai-vulnerability-exposes-users-to-javascript-injection-attacks/
- https://gbhackers.com/ibm-watsonx-ai-vulnerability/
- https://cert.kenet.or.ke/cve-2024-49785-ibm-watsonxai-cross-site-scripting-xss
- https://vuldb.com/vuln/291273
