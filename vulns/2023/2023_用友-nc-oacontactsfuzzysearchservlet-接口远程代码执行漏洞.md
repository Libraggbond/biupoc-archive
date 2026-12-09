---
title: 用友 NC OAContactsFuzzySearchServlet 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友NC
published: '2023-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iIwFDGYJU610wc4rG327J0NKR-G8Fapo84Y11NNirNjjE310PFU3igCZ2YmUvSm6u-i5cyggylJsTxo0aHvQ5ZFFQCFJJI5Y7zAGPFtN3mnXOcGFKlxYUzNNfosGhKXg
references:
- https://gobysec.net/updates#Yonyou
---

# 用友 NC OAContactsFuzzySearchServlet 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iIwFDGYJU610wc4rG327J0NKR-G8Fapo84Y11NNirNjjE310PFU3igCZ2YmUvSm6u-i5cyggylJsTxo0aHvQ5ZFFQCFJJI5Y7zAGPFtN3mnXOcGFKlxYUzNNfosGhKXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友NC
- **收录日期**：2023-11-15
- **PoC 状态**：Not yet public

## 描述

用友 NC Cloud 是一种商业级的企业资源规划云平台，为企业提供全面的管理解决方案，包括财务管理、采购管理、销售管理、人力资源管理等功能，实现企业的数字化转型和业务流程优化。用友 NC Cloud 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
