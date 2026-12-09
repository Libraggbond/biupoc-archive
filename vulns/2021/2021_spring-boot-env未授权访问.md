---
title: Spring Boot env未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: vmware
product: Spring Boot
published: '2021-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7NqOik5xLvgfP-UAPAGMWiMzVHJKmnPZiZGYv7toEYMJoIccEncYU4iTysPTBmAwuJdFgNEA-Q
references:
- https://www.ddpoc.com/DVB-2021-2485.html
---

# Spring Boot env未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7NqOik5xLvgfP-UAPAGMWiMzVHJKmnPZiZGYv7toEYMJoIccEncYU4iTysPTBmAwuJdFgNEA-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Spring Boot
- **收录日期**：2021-05-26
- **PoC 状态**：Not yet public

## 描述

spring boot env存在未授权访问漏洞，会直接泄露环境变量、内网地址、配置中的用户名等信息；并且存在命令执行漏洞的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2485.html
