---
title: ilevia EVE X1 Server get_file_content 接口存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: ilevia EVE X1 Server
published: '2025-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jXTa5gmHAkEiEKtNAES8kjkf_byKlSngHfRZZGA578NkaUIS3FDbVOIk4HpjY27shg9-0i275WmzvMMlz7Lzcq24VXCgMCyWDL-OKEXd_d_yWr0ITsEVj7fU5xZYzaYW7_5rNZA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-34518
- https://nvd.nist.gov/vuln/detail/CVE-2025-34517
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-absolute-path-traversal
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-relative-path-traversal
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://access.redhat.com/security/cve/cve-2025-34517
- https://access.redhat.com/security/cve/cve-2025-34518
- https://www.cvedetails.com/cve/CVE-2025-34518/
- https://cve.imfht.com/detail/CVE-2025-34517?lang=en
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-file-disclosure
---

# ilevia EVE X1 Server get_file_content 接口存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jXTa5gmHAkEiEKtNAES8kjkf_byKlSngHfRZZGA578NkaUIS3FDbVOIk4HpjY27shg9-0i275WmzvMMlz7Lzcq24VXCgMCyWDL-OKEXd_d_yWr0ITsEVj7fU5xZYzaYW7_5rNZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：ilevia EVE X1 Server
- **收录日期**：2025-08-15
- **PoC 状态**：Not yet public

## 描述

ilevia EVE X1 Server get_file_content接口存在任意文件读取漏洞，该漏洞允许攻击者通过构造特定的请求，访问系统中任意文件。攻击者可利用该漏洞获取敏感信息，如配置文件、用户数据或系统关键文件，从而对服务器的安全性造成威胁。由于缺乏适当的输入验证和权限控制，这一漏洞可能导致敏感数据泄露和系统被恶意操控。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-34518
- https://nvd.nist.gov/vuln/detail/CVE-2025-34517
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-absolute-path-traversal
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-relative-path-traversal
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://access.redhat.com/security/cve/cve-2025-34517
- https://access.redhat.com/security/cve/cve-2025-34518
- https://www.cvedetails.com/cve/CVE-2025-34518/
- https://cve.imfht.com/detail/CVE-2025-34517?lang=en
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-file-disclosure
