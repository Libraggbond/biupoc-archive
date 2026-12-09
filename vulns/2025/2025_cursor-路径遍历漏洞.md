---
title: Cursor 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: Cursor
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JlgY8FGl6umSpvZdICO6ptVo9umNopUsgwvI3FVtNisRRcZCNow4i5SVd3-tfi45rrM
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-64107/
- https://nvd.nist.gov/vuln/detail/CVE-2025-64107
- https://nvd.nist.gov/vuln/detail/CVE-2025-32018
- https://github.com/getcursor/cursor/security/advisories/GHSA-qjh8-mh96-fc86
- https://vuldb.com/?id.331232
- https://www.lakera.ai/blog/cursor-vulnerability-cve-2025-59944
- https://devhub.checkmarx.com/cve-details/cve-2025-32018/
- https://thehackernews.com/2025/09/cursor-ai-code-editor-flaw-enables.html
---

# Cursor 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JlgY8FGl6umSpvZdICO6ptVo9umNopUsgwvI3FVtNisRRcZCNow4i5SVd3-tfi45rrM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Cursor
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Cursor是Cursor开源的一个 AI 代码编辑器。 Cursor 0.45.0至0.48.6版本存在路径遍历漏洞，该漏洞源于未正确限制文件路径修改权限，可能导致特制上下文触发写入工作区外文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-64107/
- https://nvd.nist.gov/vuln/detail/CVE-2025-64107
- https://nvd.nist.gov/vuln/detail/CVE-2025-32018
- https://github.com/getcursor/cursor/security/advisories/GHSA-qjh8-mh96-fc86
- https://vuldb.com/?id.331232
- https://www.lakera.ai/blog/cursor-vulnerability-cve-2025-59944
- https://devhub.checkmarx.com/cve-details/cve-2025-32018/
- https://thehackernews.com/2025/09/cursor-ai-code-editor-flaw-enables.html
