---
title: Apereo CAS 反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: apereo
product: Apereo CAS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MSlyBYGoGTuudyMNuec7NPV89WXD6WASq1aGoXuqhOGfevNCsPG2Ft3b-aj8QcB0pCRZGi5H
references:
- https://www.ddpoc.com/DVB-2021-2155.html
---

# Apereo CAS 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MSlyBYGoGTuudyMNuec7NPV89WXD6WASq1aGoXuqhOGfevNCsPG2Ft3b-aj8QcB0pCRZGi5H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Apereo CAS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

ApereoCAS是一款Apereo发布的集中认证服务平台，常被用于企业内部单点登录系统。其4.1.7版本之前存在一处默认密钥的问题，利用这个默认密钥我们可以构造恶意信息触发目标反序列化漏洞，进而执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2155.html
