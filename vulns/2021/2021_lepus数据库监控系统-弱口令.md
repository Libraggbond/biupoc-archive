---
title: Lepus数据库监控系统-弱口令
cve: ''
severity: 中危
type: 弱口令
vendor: ''
product: Lepus数据库监控系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i5OL1dyFEQKZIl5WB7214zXNUeriKEiIHILQs8vaRnBUxQRUTn5i9ArAlPfkhqbRCG7TGBM4mnXG3qKhkf28
references:
- https://www.ddpoc.com/DVB-2021-366.html
---

# Lepus数据库监控系统-弱口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i5OL1dyFEQKZIl5WB7214zXNUeriKEiIHILQs8vaRnBUxQRUTn5i9ArAlPfkhqbRCG7TGBM4mnXG3qKhkf28) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：Lepus数据库监控系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Lepus数据库监控系统 【漏洞描述】Lepus是一套开源的数据库监控平台，目前已经支持MySQL、Oracle、SQLServer、MongoDB、Redis等数据库的基本监控和告警（MySQL已经支持复制监控、慢查询分析和定向推送等高级功能）。该系统存在默认用户弱口令，泄露数据库所有配置信息包括账号密码等敏感信息，还可进行增删改查等恶意操作，导致服务器处于极度不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-366.html
