---
title: OpenCode 存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: opencode
product: OpenCode
published: '2026-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WYnvCHlNSNWEVuGMqEOl7SYDLpJzueu6eD0LSPJMeHCr1iI8t1ZL3Mq0qy_Unx1CFSC8uZIKMviyvnfV_6-apFCQ
references:
- https://www.bx33661.com/blog/opencode-vulnerability-analysis/
- https://cn-sec.com/archives/5219406.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/OpenCode-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2026-22812.md
- https://cy.md/opencode-rce/
- https://nvd.nist.gov/vuln/detail/CVE-2026-22812
- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://www.bx33661.com/tags/opencode/
- https://github.com/anomalyco/opencode/issues/6355
---

# OpenCode 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WYnvCHlNSNWEVuGMqEOl7SYDLpJzueu6eD0LSPJMeHCr1iI8t1ZL3Mq0qy_Unx1CFSC8uZIKMviyvnfV_6-apFCQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：OpenCode
- **收录日期**：2026-05-07
- **PoC 状态**：Not yet public

## 描述

OpenCode 某接口存在任意文件读取漏洞，攻击者可利用该漏洞获取系统主机敏感信息。。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.bx33661.com/blog/opencode-vulnerability-analysis/
- https://cn-sec.com/archives/5219406.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/OpenCode-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2026-22812.md
- https://cy.md/opencode-rce/
- https://nvd.nist.gov/vuln/detail/CVE-2026-22812
- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://www.bx33661.com/tags/opencode/
- https://github.com/anomalyco/opencode/issues/6355
