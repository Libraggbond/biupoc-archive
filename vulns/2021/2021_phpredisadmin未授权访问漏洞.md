---
title: phpRedisAdmin未授权访问漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: redis
product: Redis
published: '2021-02-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5wEITkIqZlu5wCF8ZEZt7x9PzKjx-z4Ire3186PFBj4zgU_CALrloBub5OiRbVXGA3qwFJNEeJ_2AceDYg
references:
- https://www.ddpoc.com/DVB-2021-2315.html
---

# phpRedisAdmin未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5wEITkIqZlu5wCF8ZEZt7x9PzKjx-z4Ire3186PFBj4zgU_CALrloBub5OiRbVXGA3qwFJNEeJ_2AceDYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Redis
- **收录日期**：2021-02-23
- **PoC 状态**：Not yet public

## 描述

phpRedisAdmin是一个在线管理redis的web工具。phpRedisAdmin存在未授权访问漏洞，攻击者可利用该漏洞直接访问数据库中的数据，执行未授权操作

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2315.html
