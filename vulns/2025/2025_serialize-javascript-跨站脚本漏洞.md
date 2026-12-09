---
title: Serialize JavaScript 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Java
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3pdmnoB-Mq2AZNZpGBxuoXo72fB8vh_kKd4wMKn15UZroCSb6Tixo8Gs1GPURTzg7Kzskh3ryYy8F-Rs_iBcH5Da
references:
- https://www.nsfocus.net/vulndb/117819
- https://avd.aliyun.com/detail?id=AVD-2019-16769
- https://www.oscs1024.com/hd/MPS-2019-15864
- https://github.com/advisories/ghsa-76p7-773f-r4q5
- https://security.snyk.io/vuln/SNYK-JS-SERIALIZEJAVASCRIPT-6147607
- https://nvd.nist.gov/vuln/detail/CVE-2024-11831
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-serialize-javascript-due-improper-input-sanitization-affects-watsonxdata
- https://access.redhat.com/security/cve/CVE-2024-11831
- https://github.com/yahoo/serialize-javascript/security/advisories/GHSA-h9rv-jmmf-4pgx
- https://pragmaticwebsecurity.com/articles/spasecurity/json-stringify-xss.html
---

# Serialize JavaScript 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3pdmnoB-Mq2AZNZpGBxuoXo72fB8vh_kKd4wMKn15UZroCSb6Tixo8Gs1GPURTzg7Kzskh3ryYy8F-Rs_iBcH5Da) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Java
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

Serialize JavaScript是Yahoo开源的一个将 JavaScript 序列化为包含正则表达式和函数的 JSON 超集。 Serialize JavaScript存在跨站脚本漏洞，该漏洞源于没有正确清理某些输入。攻击者利用该漏洞可以注入恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/117819
- https://avd.aliyun.com/detail?id=AVD-2019-16769
- https://www.oscs1024.com/hd/MPS-2019-15864
- https://github.com/advisories/ghsa-76p7-773f-r4q5
- https://security.snyk.io/vuln/SNYK-JS-SERIALIZEJAVASCRIPT-6147607
- https://nvd.nist.gov/vuln/detail/CVE-2024-11831
- https://www.ibm.com/support/pages/security-bulletin-cross-site-scripting-xss-vulnerability-serialize-javascript-due-improper-input-sanitization-affects-watsonxdata
- https://access.redhat.com/security/cve/CVE-2024-11831
- https://github.com/yahoo/serialize-javascript/security/advisories/GHSA-h9rv-jmmf-4pgx
- https://pragmaticwebsecurity.com/articles/spasecurity/json-stringify-xss.html
