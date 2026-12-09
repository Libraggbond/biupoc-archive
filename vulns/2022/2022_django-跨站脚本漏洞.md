---
title: Django 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2022-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6v_B_kq3Qb0bxP4VkE5F3YLDq4ssFPHtD6DNsJWpU8sVs_46mT2DKCZn6h6DqxSaKg3eTg
references: []
---

# Django 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6v_B_kq3Qb0bxP4VkE5F3YLDq4ssFPHtD6DNsJWpU8sVs_46mT2DKCZn6h6DqxSaKg3eTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2022-07-29
- **PoC 状态**：Not yet public

## 描述

Django是Django基金会的一套基于Python语言的开源Web应用框架。该框架包括面向对象的映射器、视图系统、模板系统等。 Django REST framework 3.9.1之前版本存在安全漏洞，该漏洞源于允许XSS，因为默认的DRF Browsable API视图模板禁用了自动转义。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
