---
title: AJ-Report 数据大屏系统存在JWT密钥硬编码导致Token伪造绕过认证漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: anji-plus
product: AJ-Report
published: '2024-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EithjJ1ODXMO0mcr84nG9kmBfgqFM98mHr0xHWG4O1CTTOJhhBIAf1yDAy_uHlq0gJ268r504xyMxbpIbn-2yC_nVScz1S-BCogRWwJY2LUcxu8CrfwNG8fypqzAxh9_HQFlifwMhF6FEenSbRQW0sCB
references:
- https://www.ddpoc.com/DVB-2024-7386.html
---

# AJ-Report 数据大屏系统存在JWT密钥硬编码导致Token伪造绕过认证漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EithjJ1ODXMO0mcr84nG9kmBfgqFM98mHr0xHWG4O1CTTOJhhBIAf1yDAy_uHlq0gJ268r504xyMxbpIbn-2yC_nVScz1S-BCogRWwJY2LUcxu8CrfwNG8fypqzAxh9_HQFlifwMhF6FEenSbRQW0sCB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：AJ-Report
- **收录日期**：2024-07-03
- **PoC 状态**：Not yet public

## 描述

西安新视窗科技有限公司的AJ-Report数据大屏系统是一个完全开源的BI（商业智能）平台。该系统支持酷炫的大屏展示，能够随时随地掌控业务动态，让每个决策都有数据支撑。AJ-Report数据大屏系统存在JWT密钥硬编码导致Token伪造绕过认证漏洞，未经身份验证的远程攻击者可以利用此类漏洞获取后台账号密码已经数据库连接信息，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7386.html
