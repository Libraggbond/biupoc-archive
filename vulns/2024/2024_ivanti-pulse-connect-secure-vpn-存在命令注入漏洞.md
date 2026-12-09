---
title: Ivanti Pulse Connect Secure VPN 存在命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Ivanti Pulse Connect Secure VPN
published: '2024-01-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VuR3TkqZAGmDocFyOofI-62B9NO186XhjBNIpUqSVnJwH0VCsRThG6_wgOI33wRdUx9Y6eCTXu77DCqAYn3294JAuZ68v5mVz1a3ATnFlMaaP6o
references:
- https://stack.chaitin.com/vuldb/detail/1c43ca45-1c2f-404c-9749-dc66ee7e936f
---

# Ivanti Pulse Connect Secure VPN 存在命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VuR3TkqZAGmDocFyOofI-62B9NO186XhjBNIpUqSVnJwH0VCsRThG6_wgOI33wRdUx9Y6eCTXu77DCqAYn3294JAuZ68v5mVz1a3ATnFlMaaP6o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Ivanti Pulse Connect Secure VPN
- **收录日期**：2024-01-14
- **PoC 状态**：Not yet public

## 描述

Ivanti Connect Secure（9.x，22.x）和Ivanti Policy Secure（9.x，22.x）的Web组件中存在命令注入漏洞，允许经过身份验证的管理员发送特制请求并在设备上执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1c43ca45-1c2f-404c-9749-dc66ee7e936f
