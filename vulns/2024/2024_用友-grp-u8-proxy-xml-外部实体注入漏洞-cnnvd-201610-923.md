---
title: 用友 GRP-U8 /Proxy XML 外部实体注入漏洞（CNNVD-201610-923）
cve: ''
severity: 严重
type: SQL注入,命令执行,XML外部实体注入
vendor: 用友
product: 用友GRP-U8
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mEXO9ht7yST9NReujveoTTjDRZbiBYk_oe-7ECfFoxez92g0hoDKfwpk6y7FytwG5CNYspEklV0Ce6h1JjOXklOuLCW6nrAohqOp-bzZB-95uQj7PSbt8XjzRfk2tvKDaEI
references:
- https://gobysec.net/updates#yonyou
---

# 用友 GRP-U8 /Proxy XML 外部实体注入漏洞（CNNVD-201610-923）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mEXO9ht7yST9NReujveoTTjDRZbiBYk_oe-7ECfFoxez92g0hoDKfwpk6y7FytwG5CNYspEklV0Ce6h1JjOXklOuLCW6nrAohqOp-bzZB-95uQj7PSbt8XjzRfk2tvKDaEI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,命令执行,XML外部实体注入
- **影响产品**：用友GRP-U8
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8行政事业财务管理软件是用友公司专注于国家电子政务事业，基于云计算技术所推出的新一代产品，是我国行政事业财务领域最专业的政府财务管理软件。用友GRP-u8被曝存在XXE漏洞，该漏洞源于应用程序解析XML输入时没有限制外部实体的加载，导致可加载恶意外部文件，可以执行SQL语句，甚至可以执行系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#yonyou
