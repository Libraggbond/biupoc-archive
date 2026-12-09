---
title: IBM Cognos Analytics 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Cognos Analytics
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o_dWERSjxTNh4TiV4hnqdx40RgeA8fYjyN3tl9f1HG3IYGOKaUP7YDhNlEPRH-Y0GVAaHxLv8q9jEaMNdISuE8U4
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-30212
- https://exchange.xforce.ibmcloud.com/vulnerabilities/267451
- https://www.ibm.com/support/pages/security-bulletin-ibm-cognos-analytics-affected-cross-site-scripting-xss-vulnerability
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-affects-cognos-analytics
- https://exchange.xforce.ibmcloud.com/vulnerabilities/282780
- https://vulnerability.circl.lu/vuln/cve-2024-25041
- https://github.com/advisories/GHSA-q5mw-2cvx-mjj3
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-13549
- https://cve.imfht.com/detail/CVE-2024-25041
- https://www.ibm.com/support/pages/security-bulletin-ibm-cognos-analytics-affected-multiple-security-vulnerabilities
---

# IBM Cognos Analytics 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o_dWERSjxTNh4TiV4hnqdx40RgeA8fYjyN3tl9f1HG3IYGOKaUP7YDhNlEPRH-Y0GVAaHxLv8q9jEaMNdISuE8U4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Cognos Analytics
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

IBM Cognos Analytics是美国国际商业机器（IBM）公司的一套商业智能软件。该软件包括报表、仪表板和记分卡等，并可通过分析关键因素与关键人等内容，协助企业调整决策。 IBM Cognos Analytics 12.0.0至12.0.3版本和11.2.0至11.2.4 FP3版本存在跨站脚本漏洞，该漏洞源于列标题验证不正确，导致远程攻击者会执行恶意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2024-30212
- https://exchange.xforce.ibmcloud.com/vulnerabilities/267451
- https://www.ibm.com/support/pages/security-bulletin-ibm-cognos-analytics-affected-cross-site-scripting-xss-vulnerability
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-affects-cognos-analytics
- https://exchange.xforce.ibmcloud.com/vulnerabilities/282780
- https://vulnerability.circl.lu/vuln/cve-2024-25041
- https://github.com/advisories/GHSA-q5mw-2cvx-mjj3
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-13549
- https://cve.imfht.com/detail/CVE-2024-25041
- https://www.ibm.com/support/pages/security-bulletin-ibm-cognos-analytics-affected-multiple-security-vulnerabilities
