---
title: BSPHP存在未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ASTO5tYx4asvHgDbU1rEgmrt6Zd44TEg1AD7pOZJoN9Y8htz9tp2G-lUB6wqcPz7nbWS2VQ
references:
- https://www.ddpoc.com/DVB-2021-2150.html
---

# BSPHP存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ASTO5tYx4asvHgDbU1rEgmrt6Zd44TEg1AD7pOZJoN9Y8htz9tp2G-lUB6wqcPz7nbWS2VQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

BSPHP是一款B/S结构网络验证码系统,用于软件收费管理,目前已经兼容各种编辑调用。该工具查询用户登录日志的接口存在未授权访问，可能泄露登录用户的访问时间、登录IP、用户ID等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2150.html
