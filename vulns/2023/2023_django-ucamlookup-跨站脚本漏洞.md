---
title: django-ucamlookup 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i6ks8Mw9mlJyS6lylHAkSsqPDFtri0OReifcXLtLedir-_DDsfCxAQnyPAx_HNS9GnkmqyY4JSfO2Ax3JrD1
references: []
---

# django-ucamlookup 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i6ks8Mw9mlJyS6lylHAkSsqPDFtri0OReifcXLtLedir-_DDsfCxAQnyPAx_HNS9GnkmqyY4JSfO2Ax3JrD1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

django-ucamlookup是University of Cambridge开源的一个库。提供了有用的方法和模板来将 django 应用程序与剑桥大学查找服务集成。 django-ucamlookup 1.9.2之前版本存在跨站脚本漏洞，该漏洞源于组件Lookup Handler的未知功能存在问题，会导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
