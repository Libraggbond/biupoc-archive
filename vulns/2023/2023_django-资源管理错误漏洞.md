---
title: Django 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: djangoproject
product: Django
published: '2023-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3lYpmYJNBFuIPr5Ds2Qd6UNNzM2x9rK6LAIIDfkm99Oa1DkfCDnkW9r_au0Tlf9CdZsDz0kEWkOfqw
references: []
---

# Django 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3lYpmYJNBFuIPr5Ds2Qd6UNNzM2x9rK6LAIIDfkm99Oa1DkfCDnkW9r_au0Tlf9CdZsDz0kEWkOfqw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Django
- **收录日期**：2023-02-18
- **PoC 状态**：Not yet public

## 描述

Django是Django基金会的一套基于Python语言的开源Web应用框架。该框架包括面向对象的映射器、视图系统、模板系统等。 Django 3.2 系列 3.2.18之前版本、4.0 系列4.0.10之前版本、 4.1.系列 4.1.7 之前版本存在安全漏洞，该漏洞源于将某些输入传递给multipart表单可能会导致服务器打开的文件过多或内存耗尽，攻击者利用该漏洞可以导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
