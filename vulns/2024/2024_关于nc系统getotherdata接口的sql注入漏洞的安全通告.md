---
title: 关于NC系统getOtherData接口的sql注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC系统
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ieIHW1ZOAEBSliVOddX0BWZg5FcQbFr3sZDdlxtqbUXEO9uyHk9BGURD4YCBfD7UhBHpCOdNsgnCSSIem8zrZITslqeNBRPRaGIrEAi_dbhEDEpurkRxzDQvP7I
references:
- https://security.yonyou.com/#/noticeInfo?id=587
---

# 关于NC系统getOtherData接口的sql注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ieIHW1ZOAEBSliVOddX0BWZg5FcQbFr3sZDdlxtqbUXEO9uyHk9BGURD4YCBfD7UhBHpCOdNsgnCSSIem8zrZITslqeNBRPRaGIrEAi_dbhEDEpurkRxzDQvP7I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC系统
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

NC系统/portal/pt/oacoSchedulerEvents/getOtherData传入的参数agent存在SQL注入，攻击者可利用该漏洞获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=587
