---
title: 东胜物流软件 /Modules/ModuleGridSource.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2025-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wEsEwKfUt-s9IK4EnRFe32ocRb0DFPQVgykjGCW7kVzwsWTpws_Wria7sOBdzR3fxksWew6IhTBfFuMcl0gYy_dIIdtc9yr_dfZI1KBEqaSiyQ89Rguz
references:
- https://cn-sec.com/archives/5037981.html
- https://mrxn.net/jswz/dongsheng-Modules-ModuleGridSource-sqli.html
- https://www.gm7.org/archives/45043
- https://zone.ci/secarticles/wx/502817.html
- https://www.ddpoc.com/DVB-2025-10447.html
- https://cn-sec.com/archives/tag/modulegridsource-aspx
- https://nosec.org/m/share/5901.html
---

# 东胜物流软件 /Modules/ModuleGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wEsEwKfUt-s9IK4EnRFe32ocRb0DFPQVgykjGCW7kVzwsWTpws_Wria7sOBdzR3fxksWew6IhTBfFuMcl0gYy_dIIdtc9yr_dfZI1KBEqaSiyQ89Rguz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2025-07-21
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款用于物流管理的综合系统，提供了订单管理、运输调度等功能。该系统的 /ModuleGridSource.aspx 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5037981.html
- https://mrxn.net/jswz/dongsheng-Modules-ModuleGridSource-sqli.html
- https://www.gm7.org/archives/45043
- https://zone.ci/secarticles/wx/502817.html
- https://www.ddpoc.com/DVB-2025-10447.html
- https://cn-sec.com/archives/tag/modulegridsource-aspx
- https://nosec.org/m/share/5901.html
