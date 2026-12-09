---
title: 锐捷EG易网关管理系统 nginx.conf 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露,HW-2024
vendor: nginx
product: 锐捷EG易网关管理系统
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rWXNGpNKpCRKpVmDaGHQ92ZsJILt8PzXRgb5vEEySTfPGYEoWiZOXKL2zvzMN0PdscCigA-M7V8_3TqAxHmB6ltyexp4lgnIOnLw1evLFBVlqlaoCKM
references:
- https://gobysec.net/updates#Ruijie-EG-Easy-GW
---

# 锐捷EG易网关管理系统 nginx.conf 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rWXNGpNKpCRKpVmDaGHQ92ZsJILt8PzXRgb5vEEySTfPGYEoWiZOXKL2zvzMN0PdscCigA-M7V8_3TqAxHmB6ltyexp4lgnIOnLw1evLFBVlqlaoCKM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,HW-2024
- **影响产品**：锐捷EG易网关管理系统
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

锐捷EG易网关是一款综合网关产品，集成了先进的软硬件体系构架，并配备了DP深入分析引擎、行为分析管理引擎。这款产品能在保证网络出口高效转发的基础上，提供专业的流控功能、出色的URL过滤以及本地化的日志存储审计服务。其nginx.conf接口存在信息泄露漏洞，未授权的攻击者可能通过此接口获得敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Ruijie-EG-Easy-GW
