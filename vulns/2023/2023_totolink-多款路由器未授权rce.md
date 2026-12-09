---
title: TOTOLINK 多款路由器未授权rce
cve: ''
severity: 严重
type: 远程命令执行
vendor: totolink
product: TOTOLINK路由器
published: '2023-01-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HftB0V0HBDAOYoO_RTFIb_DUbCWhM6Xcjm0BQsWbcRxfvOKh3rwpwDYgMBywF_yC5j05d2YzDQGqrung9WgG
references:
- https://www.ddpoc.com/DVB-2023-4145.html
---

# TOTOLINK 多款路由器未授权rce

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HftB0V0HBDAOYoO_RTFIb_DUbCWhM6Xcjm0BQsWbcRxfvOKh3rwpwDYgMBywF_yC5j05d2YzDQGqrung9WgG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：TOTOLINK路由器
- **收录日期**：2023-01-29
- **PoC 状态**：Not yet public

## 描述

Totolink多款路由器产品的setUpgradeFW函数的FileName参数存在命令注入漏洞。攻击者可利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4145.html
