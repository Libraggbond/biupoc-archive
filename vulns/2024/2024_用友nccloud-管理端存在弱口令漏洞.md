---
title: 用友NCCloud 管理端存在弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: 用友
product: 用友NC
published: '2024-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DyNx5LCVY3TML4423y_Dh0DGMuOtfnGqXxYCqAMNPtB3y_pMvsvYa8EJngUh0t_hhglpwvqDlpxA3CxU-6QDGhonS-4ZCmE
references:
- https://stack.chaitin.com/vuldb/detail/1e109ca6-dc08-4d47-9ba1-9cd20a9ccfef
---

# 用友NCCloud 管理端存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DyNx5LCVY3TML4423y_Dh0DGMuOtfnGqXxYCqAMNPtB3y_pMvsvYa8EJngUh0t_hhglpwvqDlpxA3CxU-6QDGhonS-4ZCmE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：用友NC
- **收录日期**：2024-04-08
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud存在一个默认账号：supersecurity ，且在初始化的情况下，未设置密码。攻击者可以通过重置修改 supersecurity 用户的密码方式，来登录管理后台进行高危操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1e109ca6-dc08-4d47-9ba1-9cd20a9ccfef
