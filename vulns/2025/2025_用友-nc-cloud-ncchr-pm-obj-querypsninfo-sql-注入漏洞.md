---
title: 用友 NC Cloud /ncchr/pm/obj/queryPsnInfo SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC Cloud
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d6dW_suq4ttzHrJu1dfAmJvX3m2d3q2pIsv5gg-eSWKnCAs6t1KgDljBVa14v1v0jN4pU74p3fi8DuV2mYMDtQ9FAZ6fLaqeYgQwYjkv3aLter64
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://cn-sec.com/archives/3058099.html
- https://ddpoc.com/DVB-2024-7757.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
---

# 用友 NC Cloud /ncchr/pm/obj/queryPsnInfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d6dW_suq4ttzHrJu1dfAmJvX3m2d3q2pIsv5gg-eSWKnCAs6t1KgDljBVa14v1v0jN4pU74p3fi8DuV2mYMDtQ9FAZ6fLaqeYgQwYjkv3aLter64) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC Cloud
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud 是一款企业级管理软件，广泛应用于企业资源计划（ERP）管理。该漏洞存在于 /ncchr/pm/obj/queryPsnInfo 接口中，攻击者可以通过构造恶意的SQL语句，利用该漏洞执行任意SQL查询，可能导致敏感信息泄露或数据库被破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9FqueryPsnInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443510
- https://cn-sec.com/archives/3058099.html
- https://ddpoc.com/DVB-2024-7757.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
