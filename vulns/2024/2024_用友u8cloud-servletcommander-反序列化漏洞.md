---
title: 用友U8cloud ServletCommander 反序列化漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友U8+
published: '2024-01-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z2lRWIrk_INwMjFfG4nUEUq5SDx2zXOsC3pLoxSXg5A9ATQ3MM5fRMoq3YA-WQ4rfXxWaD1wqNRGmf9XkK42PhBN9XI0MSSjrfJkMA
references:
- https://www.ddpoc.com/DVB-2024-6057.html
---

# 用友U8cloud ServletCommander 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z2lRWIrk_INwMjFfG4nUEUq5SDx2zXOsC3pLoxSXg5A9ATQ3MM5fRMoq3YA-WQ4rfXxWaD1wqNRGmf9XkK42PhBN9XI0MSSjrfJkMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友U8+
- **收录日期**：2024-01-29
- **PoC 状态**：Not yet public

## 描述

用友U8cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案，全面支持多组织业务协同、营销创新、智能财务、人力服务，构建产业链制造平台，融合用友云服务，实现企业互联网资源连接、共享、协同，赋能中国成长型企业高速发展、云化创新。用友U8cloud 全版本存在反序列化漏洞。未经授权的攻击者可以通过 ServletCommander类构造特制的请求包进行反序列化漏洞利用，进而达到命令执行的效果，导致服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6057.html
