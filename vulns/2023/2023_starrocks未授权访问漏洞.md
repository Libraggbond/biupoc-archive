---
title: StarRocks未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: ''
product: StarRocks
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2A4ZbJJ6fK7-DnbUjVKLxGNcIhr7wooIZzHrb9QBkriMZF0Cjvghc-X-snzpe8Bpuo_Nm6e1TwvH
references:
- https://www.ddpoc.com/DVB-2023-5207.html
---

# StarRocks未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2A4ZbJJ6fK7-DnbUjVKLxGNcIhr7wooIZzHrb9QBkriMZF0Cjvghc-X-snzpe8Bpuo_Nm6e1TwvH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：StarRocks
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

StarRocks 是一个MPP数据库，具备水平在线扩缩容，金融级高可用，兼容 MySQL 5.7 协议和 MySQL生态，提供全面向量化引擎与多种数据源联邦查询等重要特性。StarRocks 致力于在全场景 OLAP业务上为用户提供统一的解决方案，适用于对性能，实时性，并发能力和灵活性有较高要求的各类应用场景。该数据库的8040端口提供了web页面，该页面存在未授权访问漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5207.html
