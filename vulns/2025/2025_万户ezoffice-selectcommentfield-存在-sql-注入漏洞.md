---
title: 万户ezOFFICE selectCommentField 存在 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户ezOFFICE
published: '2025-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cc7DfaO4x3NhV6QI1GLKnthGYmVsZ_O7QacB6BbBYE-whZymp871KB8fGwaC2I-ywdbEEnmWjo4PDfPCLzLLuCJ1L2Fakif8XKylbofJPWniyKAe
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectCommentField-tableId-sqli.html
- https://ddpoc.com/DVB-2025-8941.html
- https://www.wlaqsys.com/archives/12204
- https://cn-sec.com/archives/4014985.html
- https://mrxn.net/tag/ezOFFICE
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 万户ezOFFICE selectCommentField 存在 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cc7DfaO4x3NhV6QI1GLKnthGYmVsZ_O7QacB6BbBYE-whZymp871KB8fGwaC2I-ywdbEEnmWjo4PDfPCLzLLuCJ1L2Fakif8XKylbofJPWniyKAe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-03-10
- **PoC 状态**：Not yet public

## 描述

万户ezEIP是一种企业资源规划软件，旨在帮助企业管理其各个方面的业务流程。它提供了一套集成的解决方案，涵盖了财务、供应链管理、销售和市场营销、人力资源等各个领域。万户ezOFFICE selectCommentField接口处存在SQL注入漏洞，未经身份验证的远程攻击者可利用此漏洞获取数据库敏感信息，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectCommentField-tableId-sqli.html
- https://ddpoc.com/DVB-2025-8941.html
- https://www.wlaqsys.com/archives/12204
- https://cn-sec.com/archives/4014985.html
- https://mrxn.net/tag/ezOFFICE
- https://github.com/Mr-xn/Penetration_Testing_POC
