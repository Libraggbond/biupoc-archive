---
title: 惠尔顿上网行为管理平台 rdpdel.php 存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 惠尔顿上网行为管理平台
published: '2021-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZeLcBGmPWLq1BVYcK0gyfqhgvIVa40PBBKatu7m8WPglaQW7ds9Q4TPp5-_1wDCIiwS__jbehV7hfdN5UszlPCz-Dwh_mzLOXznLU3h36tq6tHEUFBSGBVrWjv6hFSmO
references:
- https://www.ddpoc.com/DVB-2021-3051.html
---

# 惠尔顿上网行为管理平台 rdpdel.php 存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZeLcBGmPWLq1BVYcK0gyfqhgvIVa40PBBKatu7m8WPglaQW7ds9Q4TPp5-_1wDCIiwS__jbehV7hfdN5UszlPCz-Dwh_mzLOXznLU3h36tq6tHEUFBSGBVrWjv6hFSmO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：惠尔顿上网行为管理平台
- **收录日期**：2021-11-23
- **PoC 状态**：Not yet public

## 描述

惠尔顿 上网行为管理平台 v10 rdpdel.php 页面，appName 参数过滤不严格，导致攻击者可执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3051.html
