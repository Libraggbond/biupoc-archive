---
title: 南大通用GBase 8c二进制漏洞
cve: ''
severity: 中危
type: 内存安全
vendor: ''
product: ''
published: '2026-09-23 15:10:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ry7IiNLsu7n_HDR0jYxITL97xr0lhn59EV017_QLh2KM2g4sEJ_CaOZGRm-puHdwOJQxPtIg9rh3eEg_Y_g
references:
- https://stack.chaitin.com/vuldb/detail/8897b80f-927b-46df-bf2b-c636f080b95b
---

# 南大通用GBase 8c二进制漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ry7IiNLsu7n_HDR0jYxITL97xr0lhn59EV017_QLh2KM2g4sEJ_CaOZGRm-puHdwOJQxPtIg9rh3eEg_Y_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：内存安全
- **收录日期**：2026-09-23 15:10:46
- **PoC 状态**：Not yet public

## 描述

GBase 8c 是天津南大通用数据技术股份有限公司推出的分析型数据库，用于数据存储、查询和统计分析。GBase 8c 存在多个二进制漏洞，攻击者可利用这些缺陷造成拒绝服务，使数据库进程异常退出或无法继续提供查询。服务中断会影响报表查询、监管统计以及依赖该库的业务系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8897b80f-927b-46df-bf2b-c636f080b95b
