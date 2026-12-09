---
title: AutoGPT 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: AutoGPT
published: '2025-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/USamiPf0ba2Mq1PKFjsuoznrYsyAZPJSjQMwqFN09mfuX3P4F6XoUhDITgxoMbxn4PhEMHU
references:
- https://cve.imfht.com/detail/CVE-2026-22038
- https://www.nsfocus.net/vulndb/140141
- https://cve.imfht.com/product/AutoGPT
- https://nvd.nist.gov/vuln/detail/cve-2025-31491
- https://github.com/Significant-Gravitas/AutoGPT/security/advisories/GHSA-ggcm-93qg-gfhp
- https://www.sentinelone.com/vulnerability-database/cve-2025-31491/
- https://www.ameeba.com/blog/cve-2025-31491-critical-vulnerability-in-autogpt-leads-to-leakage-of-cross-domain-cookies-and-protected-headers/
---

# AutoGPT 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/USamiPf0ba2Mq1PKFjsuoznrYsyAZPJSjQMwqFN09mfuX3P4F6XoUhDITgxoMbxn4PhEMHU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：AutoGPT
- **收录日期**：2025-04-18
- **PoC 状态**：Not yet public

## 描述

AutoGPT是AutoGPT开源的一个工具。用于让每个人都能使用和构建可访问的AI。 AutoGPT 0.6.1之前版本存在信息泄露漏洞，该漏洞源于请求重定向中存在跨域cookie和受保护标头泄露问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2026-22038
- https://www.nsfocus.net/vulndb/140141
- https://cve.imfht.com/product/AutoGPT
- https://nvd.nist.gov/vuln/detail/cve-2025-31491
- https://github.com/Significant-Gravitas/AutoGPT/security/advisories/GHSA-ggcm-93qg-gfhp
- https://www.sentinelone.com/vulnerability-database/cve-2025-31491/
- https://www.ameeba.com/blog/cve-2025-31491-critical-vulnerability-in-autogpt-leads-to-leakage-of-cross-domain-cookies-and-protected-headers/
