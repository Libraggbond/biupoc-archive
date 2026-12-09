---
title: MCP Inspector小于版本0.14.1存在未授权访问漏洞
cve: ''
severity: 严重
type: 认证绕过/未认证
vendor: ''
product: MCP Inspector
published: '2025-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vHn8WDjxOiDVUezFyWgn6ZPpiy4STofUVeE6Qa7fu7GdF2y1kBBwrGZ24eeFqKpQ1pgxhRusNTu0mq7FabbByBczLBiysKYsttp_jgjzxY9PHmX-eg
references:
- https://www.ddpoc.com/DVB-2025-9910.html
- https://www.anquanfuwu.net/article/detail/6853b07714037f0e4935dee4
- https://avd.aliyun.com/detail?id=AVD-2025-49596
- https://nvd.nist.gov/vuln/detail/CVE-2025-49596
- https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-7f8r-222p-6f5g
- https://www.oligo.security/blog/critical-rce-vulnerability-in-anthropic-mcp-inspector-cve-2025-49596
- https://github.com/modelcontextprotocol/inspector/commit/50df0e1ec488f3983740b4d28d2a968f12eb8979
- https://cloud.tencent.com/developer/article/2566875
- https://www.recordedfuture.com/blog/anthropic-mcp-inspector-cve-2025-49596
- http://www.xtcaq.com/nd.jsp?id=9162
---

# MCP Inspector小于版本0.14.1存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vHn8WDjxOiDVUezFyWgn6ZPpiy4STofUVeE6Qa7fu7GdF2y1kBBwrGZ24eeFqKpQ1pgxhRusNTu0mq7FabbByBczLBiysKYsttp_jgjzxY9PHmX-eg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：认证绕过/未认证
- **影响产品**：MCP Inspector
- **收录日期**：2025-08-14
- **PoC 状态**：Not yet public

## 描述

MCP Inspector小于版本0.14.1存在未授权访问漏洞，未经身份验证的攻击者能够通过标准输入输出启动MCP命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9910.html
- https://www.anquanfuwu.net/article/detail/6853b07714037f0e4935dee4
- https://avd.aliyun.com/detail?id=AVD-2025-49596
- https://nvd.nist.gov/vuln/detail/CVE-2025-49596
- https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-7f8r-222p-6f5g
- https://www.oligo.security/blog/critical-rce-vulnerability-in-anthropic-mcp-inspector-cve-2025-49596
- https://github.com/modelcontextprotocol/inspector/commit/50df0e1ec488f3983740b4d28d2a968f12eb8979
- https://cloud.tencent.com/developer/article/2566875
- https://www.recordedfuture.com/blog/anthropic-mcp-inspector-cve-2025-49596
- http://www.xtcaq.com/nd.jsp?id=9162
