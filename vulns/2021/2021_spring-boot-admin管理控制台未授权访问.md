---
title: Spring Boot Admin管理控制台未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: spring
product: Spring Boot Admin
published: '2021-08-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jH-iu-ztDE3UOpJMZq6fFZhvWvl1wSUKrsQPJXvCmjK9t-d0hrmGQ6SAhnqx23gKVKmTE0dEKpO3LIXfMmnc6fBjJCyiIfW6joE
references:
- https://www.ddpoc.com/DVB-2021-2648.html
---

# Spring Boot Admin管理控制台未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jH-iu-ztDE3UOpJMZq6fFZhvWvl1wSUKrsQPJXvCmjK9t-d0hrmGQ6SAhnqx23gKVKmTE0dEKpO3LIXfMmnc6fBjJCyiIfW6joE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Spring Boot Admin
- **收录日期**：2021-08-03
- **PoC 状态**：Not yet public

## 描述

Spring BootAdmin是一个开源社区项目，用于管理和监控SpringBoot应用程序，功能包括监控网站服务，日志管理器，服务器配置等等。BIM开发配置与运维控制台在未登录的情况下可未授权访问SpringBoot Admin管理控制台及操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2648.html
