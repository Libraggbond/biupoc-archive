---
title: 魅思CMS /api/getOrderStatus SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 魅思CMS
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wdOyaeKEOl2kAwoOFkZCBUZVIEOctjTN6lTW_HgNO42pVfUjz_cjpghiLCU42BkrjXCgTVL188eeZMU6ENG79ae4UEe1Rqk
references: []
---

# 魅思CMS /api/getOrderStatus SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wdOyaeKEOl2kAwoOFkZCBUZVIEOctjTN6lTW_HgNO42pVfUjz_cjpghiLCU42BkrjXCgTVL188eeZMU6ENG79ae4UEe1Rqk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：魅思CMS
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

魅思-视频 管理系统是一款集成了视频管理、用户管理、手机端应用封装等功能的综合性视频管理系统。该系统不仅以其强大的视频管理功能、灵活的用户管理机制、便捷的手机端应用封装功能以及高安全性和现代化的界面设计，成为了市场上备受关注的视频管理系统之一。魅思-视频管理系统 getOrderStatus 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
