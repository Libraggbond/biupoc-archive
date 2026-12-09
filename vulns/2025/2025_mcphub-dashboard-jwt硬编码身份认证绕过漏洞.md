---
title: MCPHub Dashboard JWT硬编码身份认证绕过漏洞
cve: ''
severity: 高危
type: 密码硬编码,认证绕过/未认证
vendor: ''
product: MCPHub Dashboard
published: '2025-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D32gILYIjB7G0nsaLHZkOX_G--kVtjsPDy9979PaCk9kNpGKu8XX3ZeaIBUIpRQcXgvS6fG1tJg8w0n75sT_b3WpbkCzl5ZPhRRCV-r472c
references:
- https://sebastion.dev/posts/mcphub-cwe1188
- https://sebastion.dev/posts/authentication-bypass-architectural-antipattern
- https://github.com/samanhappy/mcphub/pull/711
- https://www.cisa.gov/news-events/bulletins/sb26-110
- https://www.cisa.gov/news-events/bulletins/sb26-131
---

# MCPHub Dashboard JWT硬编码身份认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D32gILYIjB7G0nsaLHZkOX_G--kVtjsPDy9979PaCk9kNpGKu8XX3ZeaIBUIpRQcXgvS6fG1tJg8w0n75sT_b3WpbkCzl5ZPhRRCV-r472c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：密码硬编码,认证绕过/未认证
- **影响产品**：MCPHub Dashboard
- **收录日期**：2025-09-09
- **PoC 状态**：Not yet public

## 描述

MCPHub Dashboard 在身份认证过程中使用了硬编码的 JWT（JSON Web Token）密钥，导致攻击者可以通过获取或猜测该密钥，伪造任意用户的JWT 令牌，从而绕过身份认证机制，直接访问后台管理功能或获取敏感数据。该漏洞无需用户凭据即可利用，属于严重的身份认证绕过漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sebastion.dev/posts/mcphub-cwe1188
- https://sebastion.dev/posts/authentication-bypass-architectural-antipattern
- https://github.com/samanhappy/mcphub/pull/711
- https://www.cisa.gov/news-events/bulletins/sb26-110
- https://www.cisa.gov/news-events/bulletins/sb26-131
