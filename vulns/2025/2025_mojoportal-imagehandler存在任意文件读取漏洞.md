---
title: mojoPortal imagehandler存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: mojoportal
product: mojoPortal
published: '2025-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cX4L-jMhcXpanm2XdFgn0rN4fph32z5RFJvlKlz2uFc1Xa-j5DWxrkyjpONAUrSi1DfFu6PhsMJxpzZDzOju50EgcCe6UCqueqQpJTmdFbo
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-28367
- https://avd.aliyun.com/detail?id=AVD-2025-28367
- https://www.0xlanks.me/blog/cve-2025-28367-advisory/
- https://github.com/advisories/GHSA-q332-7cfx-q6r5
- https://pentest-tools.com/vulnerabilities-exploits/mojoportal-2901-directory-traversal_27002
- https://avd.aliyun.com/product?prod=mojoportal
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-28367.yaml
---

# mojoPortal imagehandler存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cX4L-jMhcXpanm2XdFgn0rN4fph32z5RFJvlKlz2uFc1Xa-j5DWxrkyjpONAUrSi1DfFu6PhsMJxpzZDzOju50EgcCe6UCqueqQpJTmdFbo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：mojoPortal
- **收录日期**：2025-08-26
- **PoC 状态**：Not yet public

## 描述

mojoPortal imagehandler存在任意文件读取漏洞，攻击者可构造恶意请求获取系统主机敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-28367
- https://avd.aliyun.com/detail?id=AVD-2025-28367
- https://www.0xlanks.me/blog/cve-2025-28367-advisory/
- https://github.com/advisories/GHSA-q332-7cfx-q6r5
- https://pentest-tools.com/vulnerabilities-exploits/mojoportal-2901-directory-traversal_27002
- https://avd.aliyun.com/product?prod=mojoportal
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-28367.yaml
