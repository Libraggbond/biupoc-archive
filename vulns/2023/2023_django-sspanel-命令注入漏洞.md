---
title: django-sspanel 命令注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: djangoproject
product: Django
published: '2023-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OdvCivqq9uSI5EgGPIN9c_gOokPU_FyZQzC3SQS2B6eskRmcvuUBzUigQ2Ztj4q_MpjIZKEYE7ziBtOl
references: []
---

# django-sspanel 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OdvCivqq9uSI5EgGPIN9c_gOokPU_FyZQzC3SQS2B6eskRmcvuUBzUigQ2Ztj4q_MpjIZKEYE7ziBtOl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Django
- **收录日期**：2023-08-05
- **PoC 状态**：Not yet public

## 描述

django-sspanel是Ehco个人开发者的一个用 diango 开发的全新的 shadowsocks 网络面板。 django-sspanel v2022.2.2 版本存在安全漏洞，该漏洞源于 sspanel/admin_view.py 的 GoodsCreateView._post 方法存在一个远程命令执行（RCE）漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
