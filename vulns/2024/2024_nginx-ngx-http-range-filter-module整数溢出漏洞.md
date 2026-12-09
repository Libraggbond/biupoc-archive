---
title: Nginx ngx_http_range_filter_module整数溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: nginx
product: Gin
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/--QvJFlzrwiWpCMI9ylzPOftVvxdIndIV0RPWwUeNn6HPC2PwF-VonhV7OjF821ODVXatT4e3lrWdGA4d5cOpkUpXMg1CuGLxW42NHZoXg
references: []
---

# Nginx ngx_http_range_filter_module整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/--QvJFlzrwiWpCMI9ylzPOftVvxdIndIV0RPWwUeNn6HPC2PwF-VonhV7OjF821ODVXatT4e3lrWdGA4d5cOpkUpXMg1CuGLxW42NHZoXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：Gin
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Nginx中存在整数溢出漏洞，该漏洞是由于ngx_http_range_filter_module.c未正确验证请求字节的范围导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
