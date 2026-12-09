---
title: IBM Watsonx.data 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM Watsonx data
published: '2025-09-22 00:22:32'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vxDKKQ6z52F9dxGf9jEXiIIokrdfnkHDu1DlEkoJKyXuY89_sAV4pp5hIjtC6Xfve17j-RlOC2ynQgiZhTw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-23081
- https://cve.imfht.com/detail/CVE-2025-36139
- https://www.ibm.com/support/pages/security-bulletin-multiple-vulnerabilities-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-data-target-attribute-handling-bootstrap-affects-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-serialize-javascript-due-improper-input-sanitization-affects-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-stored-cross-site-scripting-xss-vulnerability-ibm-lakehouse-web-ui-enables-privileged-code-injection-affects-watsonxdata
- https://cve.imfht.com/detail/CVE-2025-36139?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-36139
---

# IBM Watsonx.data 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vxDKKQ6z52F9dxGf9jEXiIIokrdfnkHDu1DlEkoJKyXuY89_sAV4pp5hIjtC6Xfve17j-RlOC2ynQgiZhTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM Watsonx data
- **收录日期**：2025-09-22 00:22:32
- **PoC 状态**：Not yet public

## 描述

IBM Watsonx.data是美国国际商业机器（IBM）公司的一款开放式数据湖仓平台。 IBM Watsonx.data 2.2版本存在跨站脚本漏洞，该漏洞源于特权用户可在Web UI中嵌入任意JavaScript代码，可能导致存储型跨站脚本攻击和凭据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-23081
- https://cve.imfht.com/detail/CVE-2025-36139
- https://www.ibm.com/support/pages/security-bulletin-multiple-vulnerabilities-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-data-target-attribute-handling-bootstrap-affects-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-serialize-javascript-due-improper-input-sanitization-affects-watsonxdata
- https://www.ibm.com/support/pages/security-bulletin-stored-cross-site-scripting-xss-vulnerability-ibm-lakehouse-web-ui-enables-privileged-code-injection-affects-watsonxdata
- https://cve.imfht.com/detail/CVE-2025-36139?lang=en
- https://www.cve.org/CVERecord?id=CVE-2025-36139
