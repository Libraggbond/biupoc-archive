---
title: Discourse 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: discourse
product: Discourse
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TnqWWTcbz8L1STMLMX7lzDmaiKnF9q6lXkYrX-5ZH98-ApJnQRVtawdCd1a_MXw57uAxt5G1bQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17264
- https://cve.imfht.com/detail/CVE-2026-32273
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17253
- https://www.nsfocus.net/vulndb/114338
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17248
- https://cve.imfht.com/detail/CVE-2026-27154
- https://www.sentinelone.com/vulnerability-database/cve-2026-32607/
- https://github.com/discourse/discourse/security/advisories/GHSA-cx83-5p6x-9qh9
- https://meta.discourse.org/t/mitigate-xss-attacks-with-content-security-policy/104243
- https://www.sentinelone.com/vulnerability-database/cve-2026-27154/
---

# Discourse 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TnqWWTcbz8L1STMLMX7lzDmaiKnF9q6lXkYrX-5ZH98-ApJnQRVtawdCd1a_MXw57uAxt5G1bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Discourse
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

Discourse是Discourse开源的一套开源的社区讨论平台。该平台包括社区、电子邮件和聊天室等功能。 Discourse存在跨站脚本漏洞，该漏洞源于攻击者可以通过发布恶意构造的一框链接在用户的浏览器上执行任意JavaScript代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17264
- https://cve.imfht.com/detail/CVE-2026-32273
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17253
- https://www.nsfocus.net/vulndb/114338
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-17248
- https://cve.imfht.com/detail/CVE-2026-27154
- https://www.sentinelone.com/vulnerability-database/cve-2026-32607/
- https://github.com/discourse/discourse/security/advisories/GHSA-cx83-5p6x-9qh9
- https://meta.discourse.org/t/mitigate-xss-attacks-with-content-security-policy/104243
- https://www.sentinelone.com/vulnerability-database/cve-2026-27154/
