---
title: 用友 U8 Cloud LoggingConfigServlet 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友U8 Cloud
published: '2023-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XxJeH5QP8dNnsTKq0Yiym-H--g1GlqS99D8EwM4YHttfnLl8FnLToqTj5JY3KRYAS3njMd4cHX3blfiWKjtTWX6-lpYRhQ1bWBr_QvFiuhlSvgKlqRp6KA
references:
- https://gobysec.net/updates#Yonyou
---

# 用友 U8 Cloud LoggingConfigServlet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XxJeH5QP8dNnsTKq0Yiym-H--g1GlqS99D8EwM4YHttfnLl8FnLToqTj5JY3KRYAS3njMd4cHX3blfiWKjtTWX6-lpYRhQ1bWBr_QvFiuhlSvgKlqRp6KA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友U8 Cloud
- **收录日期**：2023-11-08
- **PoC 状态**：Not yet public

## 描述

用友 U8 Cloud 是一种基于企业互联网理念设计的云 ERP 整体解决方案，集成了人力资源、财务会计、物流库存、客户关系和生产制造等功能，旨在推动企业实现敏捷经营、轻量化管理和简化IT操作，并提供安全可信、合规可靠的服务。用友 U8 Cloud 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
