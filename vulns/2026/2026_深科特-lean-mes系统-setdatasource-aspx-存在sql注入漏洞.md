---
title: 深科特 LEAN MES系统 SetDataSource.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r2RBn3fjnZgEl6fubgsTc2rJQZ4ikmDcWTvEGwKf7aFAre7Qc4klukqQnksQ0YMmKwZK923iEtRF2OpIZxvQPwWLVP2-2Q3SNrN9PcukDhwXeUlIKTi55gXlaH8
references:
- https://mrxn.net/jswz/lean-mes-SetDataSource-sqli.html
- https://www.ddpoc.com/DVB-2026-11052.html
---

# 深科特 LEAN MES系统 SetDataSource.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r2RBn3fjnZgEl6fubgsTc2rJQZ4ikmDcWTvEGwKf7aFAre7Qc4klukqQnksQ0YMmKwZK923iEtRF2OpIZxvQPwWLVP2-2Q3SNrN9PcukDhwXeUlIKTi55gXlaH8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

深科特 LEAN MES系统 SetDataSource.aspx 存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-SetDataSource-sqli.html
- https://www.ddpoc.com/DVB-2026-11052.html
