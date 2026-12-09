---
title: IBM CICS TX Advanced 跨站脚本漏洞
cve: ''
severity: 高危
type: XSS
vendor: ''
product: IBM CICS TX Advanced
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5D7WVwT1hQ6-prpY5Tpaw_PcEIUnvptgxTEE0XgK10HfVQQjZhRUxNrob2MFkJsUjcMV-l_UqWlfYjeU_PKSyfyQ
references:
- https://www.ibm.com/support/pages/security-bulletin-ibm-cics-tx-advanced-and-ibm-cics-tx-standard-are-vulnerable-stored-cross-site-scripting-cve-2024-41746
- https://www.ibm.com/support/pages/node/6601657
- https://nvd.nist.gov/vuln/detail/CVE-2024-41746
- https://www.nsfocus.net/vulndb/93086
- https://avd.aliyun.com/detail?id=AVD-2023-33846
- https://www.sxxdckj.com/cms/a/IBM-CICS-TX-Advanced-kua-zhan-jue-ben-lou-dong-CNVD-2024-12700.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-38360
- https://exchange.xforce.ibmcloud.com/vulnerabilities/257100
- https://cn-sec.com/archives/2217300.html
- https://www.ibm.com/support/pages/security-bulletin-ibm-cics-tx-advanced-web-pages-are-vulnerable-cross-site-scripting-and-cross-site-request-forgery-attacks-0
---

# IBM CICS TX Advanced 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5D7WVwT1hQ6-prpY5Tpaw_PcEIUnvptgxTEE0XgK10HfVQQjZhRUxNrob2MFkJsUjcMV-l_UqWlfYjeU_PKSyfyQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XSS
- **影响产品**：IBM CICS TX Advanced
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

IBM CICS TX Advanced是美国国际商业机器（IBM）公司的一个事务处理监控系统，用于在企业环境中运行大规模、高事务量的应用程序。 IBM CICS TX Advanced 10.1和11.1版本存在跨站脚本漏洞，该漏洞源于容易受到存储型跨站脚本攻击，允许用户在Web UI中嵌入任意JavaScript代码，从而改变预期功能导致受信任会话中的凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ibm.com/support/pages/security-bulletin-ibm-cics-tx-advanced-and-ibm-cics-tx-standard-are-vulnerable-stored-cross-site-scripting-cve-2024-41746
- https://www.ibm.com/support/pages/node/6601657
- https://nvd.nist.gov/vuln/detail/CVE-2024-41746
- https://www.nsfocus.net/vulndb/93086
- https://avd.aliyun.com/detail?id=AVD-2023-33846
- https://www.sxxdckj.com/cms/a/IBM-CICS-TX-Advanced-kua-zhan-jue-ben-lou-dong-CNVD-2024-12700.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-38360
- https://exchange.xforce.ibmcloud.com/vulnerabilities/257100
- https://cn-sec.com/archives/2217300.html
- https://www.ibm.com/support/pages/security-bulletin-ibm-cics-tx-advanced-web-pages-are-vulnerable-cross-site-scripting-and-cross-site-request-forgery-attacks-0
