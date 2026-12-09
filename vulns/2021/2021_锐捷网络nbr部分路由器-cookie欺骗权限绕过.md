---
title: 锐捷网络NBR部分路由器-cookie欺骗权限绕过
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: 锐捷
product: 锐捷网络NBR部分 路由器
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rAtTT4yCqwJMdi5hFKHO_kGFPS0x2J0Vu-LEF3x54QM5X-RTCxeIYCbrTU7p8DsHveykA1O8O4YQrtvsIDeZC9wKM1RBB_OjTU0kZijA1jFm6A
references:
- https://www.ddpoc.com/DVB-2021-1924.html
---

# 锐捷网络NBR部分路由器-cookie欺骗权限绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rAtTT4yCqwJMdi5hFKHO_kGFPS0x2J0Vu-LEF3x54QM5X-RTCxeIYCbrTU7p8DsHveykA1O8O4YQrtvsIDeZC9wKM1RBB_OjTU0kZijA1jFm6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：锐捷网络NBR部分 路由器
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】锐捷网络NBR部分路由器 【漏洞描述】在锐捷网络设备保留的两个账号manager和guest，并且这两个账号都不能删除，只要成功登录其中一个账号，就能通过cookie欺骗读取交换机的所有功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1924.html
