---
title: Langflow /api/v1/files/profile_pictures/../langflow.db 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: langflow
product: Langflow
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/quXdvLQVV0w1aBewh_7Fv9rZxZ7pTw8cYtkmPUYh1hEDeJYwvXXrBw_EspdB_RKMxeIJ-DNehQMINbRtwYTxDsmV_zHtIpyZZjTjk8HLMweM0HC4AcChjdZ_
references:
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-ph9w-r52h-28p7
- https://nvd.nist.gov/vuln/detail/CVE-2026-33497
- https://advisories.gitlab.com/pypi/langflow/CVE-2026-33497/
- https://codepathfinder.dev/blog/langflow-knowledge-bases-path-traversal-variant-analysis
- https://db.gcve.eu/vuln/CVE-2026-33497
- https://www.codeant.ai/vulnerability-database/cve-2026-33497
- https://github.com/advisories/GHSA-ph9w-r52h-28p7
---

# Langflow /api/v1/files/profile_pictures/../langflow.db 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/quXdvLQVV0w1aBewh_7Fv9rZxZ7pTw8cYtkmPUYh1hEDeJYwvXXrBw_EspdB_RKMxeIJ-DNehQMINbRtwYTxDsmV_zHtIpyZZjTjk8HLMweM0HC4AcChjdZ_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Langflow
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

Langflow 是一款用于构建和部署语言模型的工具。该漏洞为路径遍历漏洞，攻击者可以通过构造恶意请求访问服务器上的任意文件，可能导致敏感信息泄露或其他安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/langflow-ai/langflow/security/advisories/GHSA-ph9w-r52h-28p7
- https://nvd.nist.gov/vuln/detail/CVE-2026-33497
- https://advisories.gitlab.com/pypi/langflow/CVE-2026-33497/
- https://codepathfinder.dev/blog/langflow-knowledge-bases-path-traversal-variant-analysis
- https://db.gcve.eu/vuln/CVE-2026-33497
- https://www.codeant.ai/vulnerability-database/cve-2026-33497
- https://github.com/advisories/GHSA-ph9w-r52h-28p7
