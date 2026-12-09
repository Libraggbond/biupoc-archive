---
title: Django-site-admin /admin/login/ 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: djangoproject
product: Django
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b6jD5FRd9lsBpclumH29-IfGY6Ylwf-e7o0TYukr-QUFWcyY-IaLguKuFAAmjAxaZc4rbdpWvFu0eea1VR6ay9jSVRUSwZc
references:
- https://gobysec.net/updates#Django
---

# Django-site-admin /admin/login/ 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b6jD5FRd9lsBpclumH29-IfGY6Ylwf-e7o0TYukr-QUFWcyY-IaLguKuFAAmjAxaZc4rbdpWvFu0eea1VR6ay9jSVRUSwZc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Django
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

Django 最强大的部分之一是自动管理界面。它从你的模型中读取元数据，提供一个快速的、以模型为中心的界面，受信任的用户可以管理你网站上的内容。管理的推荐使用范围仅限于一个组织的内部管理工具。它不打算用于围绕你的整个前端构建。Django-site-admin&nbsp;/admin/login/?next=/admin/ 存在默认口令漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Django
