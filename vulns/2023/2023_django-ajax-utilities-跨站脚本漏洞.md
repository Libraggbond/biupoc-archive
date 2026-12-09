---
title: Django AJAX Utilities 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: djangoproject
product: Django
published: '2023-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XBH8SRAB2oO7FCMFca0VZXorq7S_hNVy2jTtWwKrZK0Oe5OxpaYziOrTJVhLhomid0VSsfoKiWYehsP6XUMHjtR0zA
references: []
---

# Django AJAX Utilities 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XBH8SRAB2oO7FCMFca0VZXorq7S_hNVy2jTtWwKrZK0Oe5OxpaYziOrTJVhLhomid0VSsfoKiWYehsP6XUMHjtR0zA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Django
- **收录日期**：2023-03-11
- **PoC 状态**：Not yet public

## 描述

Django AJAX Utilities是Mobile Vikings个人开发者的一些使分页和制表更容易的实用程序。 Django AJAX Utilities 1.2.1及之前版本存在跨站脚本漏洞，该漏洞源于组件 Backslash Handler 中的文件 django_ajax/static/ajax-utilities/js/pagination.js 中的函数Pagination存在安全问题，通过参数 url 会导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
