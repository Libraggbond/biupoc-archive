---
title: Langflow /api/v1/auto_login 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: langflow
product: Langflow
published: '2026-04-17'
poc: Public
language: http
source: https://gobysec.net/updates#
biupoc_url: https://poc.biu.life/ti/UNtYW_J8TQZiCeCF32COc66ZWDUpeZvMxA5I7_abZh-3fUH-i1ibPPfZHjmogHBOVI9vmdzsFIP5BRs5hW1kSYCY8KVdcsCL38Smqw
references:
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.gm7.org/archives/98456
- https://www.ctfiot.com/305001.html
- https://www.ddpoc.com/DVB-2026-10989.html
- https://www.gm7.org/archives/64578
- https://cn-sec.com/archives/5135014.html
- https://cloud.tencent.com/developer/article/2580276
- https://www.gm7.org/archives/62421
- https://www.tenable.com/plugins/nessus/304684
- https://www.sonicwall.com/blog/langflow-ai-code-injection-to-rce-flaw
- https://medium.com/@aviral23/cve-2026-33017-how-i-found-an-unauthenticated-rce-in-langflow-by-reading-the-code-they-already-dc96cdce5896
- https://www.sysdig.com/blog/cve-2026-33017-how-attackers-compromised-langflow-ai-pipelines-in-20-hours
---

# Langflow /api/v1/auto_login 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UNtYW_J8TQZiCeCF32COc66ZWDUpeZvMxA5I7_abZh-3fUH-i1ibPPfZHjmogHBOVI9vmdzsFIP5BRs5hW1kSYCY8KVdcsCL38Smqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Langflow
- **收录日期**：2026-04-17
- **PoC 状态**：Public

## 描述

Langflow是一个开源的可视化AI应用构建平台，由DataStax公司开发和维护，提供拖拽式的工作流编排界面，支持构建基于LangChain的AI应用，涵盖大语言模型集成、向量数据库连接、Agent编排等功能，广泛应用于企业级AI应用开发、RAG系统构建等场景。Langflow的/api/v1/auto_login接口存在信息泄露漏洞，未经身份验证的攻击者可直接访问该接口获取有效的JWT access_token，利用该token可冒充合法用户访问系统受保护的资源和功能。

## PoC

```http
GET /api/v1/auto_login HTTP/1.1
```

独立文件：[`pocs/2026/2026_langflow-api-v1-auto-login-未授权访问漏洞.http`](../../pocs/2026/2026_langflow-api-v1-auto-login-未授权访问漏洞.http)


## 参考链接

- 来源：https://gobysec.net/updates#
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.gm7.org/archives/98456
- https://www.ctfiot.com/305001.html
- https://www.ddpoc.com/DVB-2026-10989.html
- https://www.gm7.org/archives/64578
- https://cn-sec.com/archives/5135014.html
- https://cloud.tencent.com/developer/article/2580276
- https://www.gm7.org/archives/62421
- https://www.tenable.com/plugins/nessus/304684
- https://www.sonicwall.com/blog/langflow-ai-code-injection-to-rce-flaw
- https://medium.com/@aviral23/cve-2026-33017-how-i-found-an-unauthenticated-rce-in-langflow-by-reading-the-code-they-already-dc96cdce5896
- https://www.sysdig.com/blog/cve-2026-33017-how-attackers-compromised-langflow-ai-pipelines-in-20-hours
