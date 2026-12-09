---
title: AIClient2API /api/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: AIClient2API
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W8QNFaFOwicjqpu0X9_qsFi-Wv0wXEZrONbOBHW8REY8orZgEQXn4kdDWl1HGEleF2_V2BpeHhRBaVSKLYDIp6KxBv3Q
references:
- https://github.com/justlovemaki/AIClient2API
- https://github.com/justlovemaki/AIClient2API/blob/main/README.md
- https://zhuanlan.zhihu.com/p/2010777968587327072
- https://post.smzdm.com/p/az8pdv90
- https://cloud.tencent.com/developer/article/2632558
---

# AIClient2API /api/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W8QNFaFOwicjqpu0X9_qsFi-Wv0wXEZrONbOBHW8REY8orZgEQXn4kdDWl1HGEleF2_V2BpeHhRBaVSKLYDIp6KxBv3Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：AIClient2API
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

AIClient2API 是一个突破客户端限制的 API 代理服务，将 Gemini、Antigravity、Codex, Grok、Kiro 等原本仅限客户端内使用的免费大模型，转换为可供任何应用调用的标准 OpenAI 兼容接口。AIClient2API存在默认口令 admin123。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/justlovemaki/AIClient2API
- https://github.com/justlovemaki/AIClient2API/blob/main/README.md
- https://zhuanlan.zhihu.com/p/2010777968587327072
- https://post.smzdm.com/p/az8pdv90
- https://cloud.tencent.com/developer/article/2632558
