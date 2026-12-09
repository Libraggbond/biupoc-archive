---
title: 安科瑞智能环保云平台 /getmonitorrealdata SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI,HW-2025
vendor: ''
product: 安科瑞智能环保云平台
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LEI_D5d71WBzalTHUrRkD12KYRbRzKFU9ohBLiiUVZRZewJ5lgsMFeqiM0W4heEBBqrvFBbhhwN2QrEq6ShqYGKaqRIIkTqmLvwTS02lrz0wnuNefqk43Vf9AuQEfA
references:
- https://ddpoc.com/DVB-2025-9528.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/4221978.html
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4294684.html
---

# 安科瑞智能环保云平台 /getmonitorrealdata SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LEI_D5d71WBzalTHUrRkD12KYRbRzKFU9ohBLiiUVZRZewJ5lgsMFeqiM0W4heEBBqrvFBbhhwN2QrEq6ShqYGKaqRIIkTqmLvwTS02lrz0wnuNefqk43Vf9AuQEfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI,HW-2025
- **影响产品**：安科瑞智能环保云平台
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

安科瑞智能环保云平台是一款用于环境监测和管理的智能化云平台，提供实时数据监控和分析功能。该平台的POST /Swicth/getmonitorrealdata接口存在SQL注入漏洞，攻击者可以通过构造恶意参数'swicthId'触发注入，导致数据库信息泄露或控制。此漏洞危害程度高，可能导致敏感数据泄露或系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9528.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5887.html
- https://cn-sec.com/archives/4221978.html
- https://www.gm7.org/archives/32778
- https://cn-sec.com/archives/4294684.html
