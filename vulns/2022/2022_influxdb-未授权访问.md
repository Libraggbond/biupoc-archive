---
title: influxDB 未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: influxdata
product: InfluxDB
published: '2022-06-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9eywRhGfqlCtb90MVbqDsgv2kUOyuyXz6h134dfzv_P6Y9kye9hsfWg5oiJX6AOiKA
references:
- https://www.ddpoc.com/DVB-2022-3711.html
---

# influxDB 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9eywRhGfqlCtb90MVbqDsgv2kUOyuyXz6h134dfzv_P6Y9kye9hsfWg5oiJX6AOiKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：InfluxDB
- **收录日期**：2022-06-27
- **PoC 状态**：Not yet public

## 描述

influxdb是一款著名的时序数据库，其使用jwt作为鉴权方式。在用户开启了认证，但未设置参数shared-secret的情况下，jwt的认证密钥为空字符串，此时攻击者可以伪造任意用户身份在influxdb中执行SQL语句。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3711.html
