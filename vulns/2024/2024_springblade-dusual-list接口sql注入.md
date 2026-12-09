---
title: SpringBlade dusual/list接口SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: spring
product: SpringBlade
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ygPJPTkVNk85bvT2cjqHKLFCOqJV3SX5jVRpW8AcAxRdQxYI-z8St-MJZ-ELKWu4NLN5epUEUV5loUzFSww9
references: []
---

# SpringBlade dusual/list接口SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ygPJPTkVNk85bvT2cjqHKLFCOqJV3SX5jVRpW8AcAxRdQxYI-z8St-MJZ-ELKWu4NLN5epUEUV5loUzFSww9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SpringBlade
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

SpringBlade框架是一个基于Spring Boot的快速开发框架，它提供了一系列的开箱即用的功能模块，包括认证和授权功能。SpringBladedusual/list接口存在SQL注入漏洞。攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
