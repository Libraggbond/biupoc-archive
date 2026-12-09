---
title: 用友NC down/bill 存在 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1n-2wO5bwegYGsJ3IXF4gY__6zuMk8DtZTqqbC17UjlBYjFm0IxJb9wkLBzMGF6ZEhN41-BLBJ6SIMWn9Ll1WZfIe3OB
references:
- https://www.ddpoc.com/DVB-2024-7000.html
---

# 用友NC down/bill 存在 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1n-2wO5bwegYGsJ3IXF4gY__6zuMk8DtZTqqbC17UjlBYjFm0IxJb9wkLBzMGF6ZEhN41-BLBJ6SIMWn9Ll1WZfIe3OB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-05-01
- **PoC 状态**：Not yet public

## 描述

用友UFIDA-NC是一款企业管理软件，由用友软件开发和推出。该软件提供了一套完整的企业管理解决方案，包括财务管理、人力资源管理、供应链管理、生产管理等功能模块，可以帮助企业实现全面的管理和运营。用友NC系统可利用down/bill接口中的id参数进行sql注入攻击，从而窃取服务器的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7000.html
