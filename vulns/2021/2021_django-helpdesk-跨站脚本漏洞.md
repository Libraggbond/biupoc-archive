---
title: django-helpdesk 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2021-11-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OGF4y2AZo1jks2bwh39EKMDmpgKrXc1Gjj2UKtACy49TiJ0WfZzB9Yx8uKlhlJelKKSG70P1Z1qh41w7pg
references: []
---

# django-helpdesk 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OGF4y2AZo1jks2bwh39EKMDmpgKrXc1Gjj2UKtACy49TiJ0WfZzB9Yx8uKlhlJelKKSG70P1Z1qh41w7pg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2021-11-13
- **PoC 状态**：Not yet public

## 描述

Django-Helpdesk是一个 Django 应用程序。。用于管理内部服务台票证。 django-helpdesk存在跨站脚本漏洞，该漏洞源于django-helpdesk在Web页面生成过程中缺少对于用户输入的有效过滤与转义。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
