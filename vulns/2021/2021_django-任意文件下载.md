---
title: Django 任意文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: djangoproject
product: Django
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AVv6vTzoz93vNnA-uyMThZXjHzhVoHfWCM8SYJJsO6c1266L5_5FrtAuY52_4mqcA-c
references:
- https://www.ddpoc.com/DVB-2021-1846.html
---

# Django 任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AVv6vTzoz93vNnA-uyMThZXjHzhVoHfWCM8SYJJsO6c1266L5_5FrtAuY52_4mqcA-c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：Django
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Django 【漏洞描述】Django在处理GET请求时，直接取path，然后使用open函数打开path对应的静态文件，对path未做任何判断和过滤,导致任意文件读取下载，下载数据库等敏感等配置文件内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1846.html
