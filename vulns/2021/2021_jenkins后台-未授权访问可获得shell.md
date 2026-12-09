---
title: jenkins后台-未授权访问可获得Shell
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: jenkins
product: Jenkins
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GIf0MYNZHIl5oOR6nGaF2n6RfDjwUVINg6Ll5VcxBrLVVAdIZuPiVHc5kamAXULoxLx4kBwAwi7YEb8nEgt-ifsUEPirlQ
references:
- https://www.ddpoc.com/DVB-2021-1150.html
---

# jenkins后台-未授权访问可获得Shell

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GIf0MYNZHIl5oOR6nGaF2n6RfDjwUVINg6Ll5VcxBrLVVAdIZuPiVHc5kamAXULoxLx4kBwAwi7YEb8nEgt-ifsUEPirlQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Jenkins
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】jenkins 【漏洞描述】jenkins未授权访问可导致访问后台可getshell，泄漏了用户信息并可在服务器上执行任意命令，写入后门，从而入侵服务器，获取服务器的管理员权限，危害巨大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1150.html
