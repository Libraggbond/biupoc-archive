---
title: Bitbucket 登录绕过漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: atlassian
product: Bitbucket
published: '2023-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pHOwNz5hbJZXTY2XAdELccfvEZjQIneJwBklPUl1JOwGjS1tcqZrK07FVltzYfUJ8p_ocuG59Q
references:
- https://www.ddpoc.com/DVB-2023-4388.html
---

# Bitbucket 登录绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pHOwNz5hbJZXTY2XAdELccfvEZjQIneJwBklPUl1JOwGjS1tcqZrK07FVltzYfUJ8p_ocuG59Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Bitbucket
- **收录日期**：2023-05-30
- **PoC 状态**：Not yet public

## 描述

此错误已修复并部署在 Bitbucket Server > 4.8 上。Bitbucket 由 Atlassian 团队开发。其中出现了一个通过 %20绕过权限的漏洞，导致任意用户可获取敏感数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4388.html
