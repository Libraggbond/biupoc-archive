---
title: 西软云XMS /ItfServerRS/rest/ideas/getresponseasync XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: ''
product: 西软云XMS
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qeut12qsy9BJZVpMwzOJwjcoJSb_KUnbd-koTX1C26cfg5WY08lTwaXQ9S_mtl1XVAVOIZy-3BxwrIx6jDOGmbB10w-ylZcQYh-UOyCwx3oVCY7VfWoXOCktnL7QbmXnn8xDt25lMKkMxe0
references:
- https://cn-sec.com/archives/2665897.html
- https://www.ddpoc.com/DVB-2024-6813.html
- https://bdziyi.com/9522/
- https://blog.csdn.net/cobra_cobra/article/details/136406452
---

# 西软云XMS /ItfServerRS/rest/ideas/getresponseasync XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qeut12qsy9BJZVpMwzOJwjcoJSb_KUnbd-koTX1C26cfg5WY08lTwaXQ9S_mtl1XVAVOIZy-3BxwrIx6jDOGmbB10w-ylZcQYh-UOyCwx3oVCY7VfWoXOCktnL7QbmXnn8xDt25lMKkMxe0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：西软云XMS
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

西软云XMS是杭州西软科技有限公司推出的酒店管理系统，涵盖前台管理、客房管理、预订管理、财务管理、餐饮管理等核心业务模块。该产品采用云计算架构，支持多酒店、多业态协同管理，广泛应用于星级酒店、商务酒店、度假村等住宿业态，帮助酒店实现数字化运营和精细化管理。西软云XMS /ItfServerRS/rest/ideas/getresponseasync 接口存在 XML 外部实体注入漏洞，攻击者可通过构造恶意 XML 请求触发 OOB 请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2665897.html
- https://www.ddpoc.com/DVB-2024-6813.html
- https://bdziyi.com/9522/
- https://blog.csdn.net/cobra_cobra/article/details/136406452
