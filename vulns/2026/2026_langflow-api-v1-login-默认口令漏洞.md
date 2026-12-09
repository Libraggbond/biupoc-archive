---
title: Langflow /api/v1/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: langflow
product: Langflow
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KvPiPnItDrmr7MCG238Cgxlkvj-zcYy2O9_LWUHvmwz90i593n3Lc1oSq7OZ3l8GL4jel5UMfREHmnKZQpH5kpVbgbc
references:
- https://www.ddpoc.com/DVB-2026-10944.html
- https://zhuanlan.zhihu.com/p/2036117482176500896
- https://docs.langflow.org/api-keys-and-authentication
- https://www.ddpoc.com/DVB-2026-10989.html
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.obsidiansecurity.com/blog/cve-2025-34291-critical-account-takeover-and-rce-vulnerability-in-the-langflow-ai-agent-workflow-platform
---

# Langflow /api/v1/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KvPiPnItDrmr7MCG238Cgxlkvj-zcYy2O9_LWUHvmwz90i593n3Lc1oSq7OZ3l8GL4jel5UMfREHmnKZQpH5kpVbgbc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Langflow
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

Langflow /api/v1/login 默认口令漏洞，是由于该应用存在默认账号密码langflow/langflow且未强制修改，攻击者可直接向/api/v1/login接口发送携带默认凭证的 POST 请求，无需授权即可登录后台获取管理员权限，进而控制整个系统，属于高危未授权访问漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10944.html
- https://zhuanlan.zhihu.com/p/2036117482176500896
- https://docs.langflow.org/api-keys-and-authentication
- https://www.ddpoc.com/DVB-2026-10989.html
- https://github.com/langflow-ai/langflow/security/advisories/GHSA-vwmf-pq79-vjvx
- https://www.obsidiansecurity.com/blog/cve-2025-34291-critical-account-takeover-and-rce-vulnerability-in-the-langflow-ai-agent-workflow-platform
