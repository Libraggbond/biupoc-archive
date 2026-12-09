---
title: 中成科信票务管理系统 /SystemManager/TicketSystem/ReturnTicketPlance.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ''
published: '2026-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qv6COJIrHK2AjYK74JmAnP_mB5n-4mE-x5hY3-m0pqo0hsTkNBjeZuo4hKL8sqjJGBjBVmQ6GLtMP1ENcD5uKQYMEv4UT7bWdXyj0bqtFMkjyJ2VKcPt3Ohn2NdA5ISOs0bJ3dU-BGGUv1UgZG_I8rLixL09oCE
references:
- https://gobysec.net/updates#
---

# 中成科信票务管理系统 /SystemManager/TicketSystem/ReturnTicketPlance.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qv6COJIrHK2AjYK74JmAnP_mB5n-4mE-x5hY3-m0pqo0hsTkNBjeZuo4hKL8sqjJGBjBVmQ6GLtMP1ENcD5uKQYMEv4UT7bWdXyj0bqtFMkjyJ2VKcPt3Ohn2NdA5ISOs0bJ3dU-BGGUv1UgZG_I8rLixL09oCE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-08-31
- **PoC 状态**：Not yet public

## 描述

中成科信票务管理系统是北京中成科信科技发展有限公司面向旅游景区、演出剧院、体育场馆等场景打造的智慧票务管理平台，提供票类策略管控、售票流程管控、门票核验、营销渠道管理、财务结算等核心功能，支持二维码、RFID等多种防伪载体以及闸机、手持终端等多种检票方式，广泛应用于景区、场馆及活动票务运营。中成科信票务管理系统 /SystemManager/TicketSystem/ReturnTicketPlance.ashx 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
