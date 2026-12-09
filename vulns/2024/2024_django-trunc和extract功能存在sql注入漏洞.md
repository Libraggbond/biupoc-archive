---
title: Django Trunc和Extract功能存在SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: djangoproject
product: Django
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BI2ddyuas6O3JVVmM-eoiYzV5LS_Bz2AQr2ko8xopPtjfT119jEzGoH6ZB_Hi_8wJlcdfqlPM3RhKTo00l4Im5mKzV6mlI2S5zZq9A
references: []
---

# Django Trunc和Extract功能存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BI2ddyuas6O3JVVmM-eoiYzV5LS_Bz2AQr2ko8xopPtjfT119jEzGoH6ZB_Hi_8wJlcdfqlPM3RhKTo00l4Im5mKzV6mlI2S5zZq9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Django
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Django存在两处SQL注入漏洞。此漏洞是由于对外部输入校验不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
