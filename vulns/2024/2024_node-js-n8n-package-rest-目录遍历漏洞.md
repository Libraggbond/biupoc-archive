---
title: Node.js N8n Package rest 目录遍历漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: nodejs
product: Node.js
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jzVYak2i8uHiqDp9Hxjyv4y6zyEVdlm2KnUh9h16DP9GtCYQavj3yqgdWodMAnaLIdWJGH1DHc2thmMYz6nOZUSYj6k
references:
- https://security.snyk.io/vuln/SNYK-JS-N8N-5518109
- https://github.com/n8n-io/n8n/security/advisories/GHSA-2vx9-7wpg-88jq
- https://www.synacktiv.com/sites/default/files/2023-05/Synacktiv-N8N-Multiple-Vulnerabilities_0.pdf
- https://feedly.com/cve/CVE-2023-27562
- https://security.snyk.io/package/npm/n8n/0.186.0
- https://www.twcert.org.tw/tw/cp-104-10688-91d6d-1.html
- https://hakaisecurity.io/en-n8naked-exploring-security-misconfigurations-in-n8n/research-blog/
- https://www.resecurity.com/blog/article/cve-2025-68613-remote-code-execution-via-expression-injection-in-n8n-2
---

# Node.js N8n Package rest 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jzVYak2i8uHiqDp9Hxjyv4y6zyEVdlm2KnUh9h16DP9GtCYQavj3yqgdWodMAnaLIdWJGH1DHc2thmMYz6nOZUSYj6k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：Node.js
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

Node.js N8n Package存在目录遍历漏洞，此漏洞是由于rest接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.snyk.io/vuln/SNYK-JS-N8N-5518109
- https://github.com/n8n-io/n8n/security/advisories/GHSA-2vx9-7wpg-88jq
- https://www.synacktiv.com/sites/default/files/2023-05/Synacktiv-N8N-Multiple-Vulnerabilities_0.pdf
- https://feedly.com/cve/CVE-2023-27562
- https://security.snyk.io/package/npm/n8n/0.186.0
- https://www.twcert.org.tw/tw/cp-104-10688-91d6d-1.html
- https://hakaisecurity.io/en-n8naked-exploring-security-misconfigurations-in-n8n/research-blog/
- https://www.resecurity.com/blog/article/cve-2025-68613-remote-code-execution-via-expression-injection-in-n8n-2
