---
title: Docker remote api-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: docker
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F0NAmY4JDR2gWKdUreBaKmBl1c_-G2C4ME8mXpEp6DtXfHIWaVwYP1X0FFppwfAhXDgA7JvDLrFHBA
references:
- https://www.ddpoc.com/DVB-2021-922.html
---

# Docker remote api-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F0NAmY4JDR2gWKdUreBaKmBl1c_-G2C4ME8mXpEp6DtXfHIWaVwYP1X0FFppwfAhXDgA7JvDLrFHBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：docker
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Docker remote api 【漏洞描述】 remoteapi默认是可以不需要认证能直接访问，能直接对docker进行操作,导致未授权访问漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-922.html
