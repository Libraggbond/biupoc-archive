---
title: 索贝融媒体 /sobey-mchEditor/tianma/op SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝融媒体
published: '2025-08-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-a9PjD_aE3A17AvrWjPCcpfkUvMNM8_7pGu10qAyOpxhsMm4Ca4pU5xS2hIVAYI_XUE2Cqvmu7WBSw7y2F5kMoYIDoi15w5AtoaEOjLfUp2baoXUWg
references:
- https://mrxn.net/jswz/sobey-tianma-op-ids-sqli.html
- https://www.ddpoc.com/DVB-2025-9938.html
- https://bdziyi.com/60344/
- https://cn-sec.com/archives/tag/%E7%B4%A2%E8%B4%9D%E8%9E%8D
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://www.ddpoc.com/DVB-2024-8478.html
- https://nosec.org/m/share/5900.html
---

# 索贝融媒体 /sobey-mchEditor/tianma/op SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-a9PjD_aE3A17AvrWjPCcpfkUvMNM8_7pGu10qAyOpxhsMm4Ca4pU5xS2hIVAYI_XUE2Cqvmu7WBSw7y2F5kMoYIDoi15w5AtoaEOjLfUp2baoXUWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝融媒体
- **收录日期**：2025-08-18
- **PoC 状态**：Not yet public

## 描述

索贝产品中的 /sobey-mchEditor/tianma/op接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-tianma-op-ids-sqli.html
- https://www.ddpoc.com/DVB-2025-9938.html
- https://bdziyi.com/60344/
- https://cn-sec.com/archives/tag/%E7%B4%A2%E8%B4%9D%E8%9E%8D
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%88%90%E9%83%BD%E7%B4%A2%E8%B4%9D%E6%95%B0%E7%A0%81%E7%A7%91%E6%8A%80/%E7%B4%A2%E8%B4%9D%E8%9E%8D%E5%AA%92%E4%BD%93restore%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1859196223271780353
- https://www.ddpoc.com/DVB-2024-8478.html
- https://nosec.org/m/share/5900.html
