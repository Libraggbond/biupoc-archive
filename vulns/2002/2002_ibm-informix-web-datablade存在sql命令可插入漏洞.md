---
title: IBM Informix Web DataBlade存在SQL命令可插入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: IBM Informix Web DataBlade
published: '2002-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jauLuuAC1NebGPlTg1xwiUFMF9W167tfC-2Ofw60tWZoMJeWWesYlZV_ye0Z7nM1jyh49H74z_6bRaHJCTfRPXFiAzG-EteaVlvEPYegV1XL39U
references: []
---

# IBM Informix Web DataBlade存在SQL命令可插入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jauLuuAC1NebGPlTg1xwiUFMF9W167tfC-2Ofw60tWZoMJeWWesYlZV_ye0Z7nM1jyh49H74z_6bRaHJCTfRPXFiAzG-EteaVlvEPYegV1XL39U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：IBM Informix Web DataBlade
- **收录日期**：2002-07-03
- **PoC 状态**：Not yet public

## 描述

Informix是由IBM发布和维护的企业级数据库产品，其中Informix Web DataBlade是连接Informix数据库和Web服务器的接口。 Informix Web DataBlade对用户输入缺少正确的检查和过滤，可导致任意SQL命令可执行，造成文件可访问数据库改动，以informax进程执行任意命令等操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
