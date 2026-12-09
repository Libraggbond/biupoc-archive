---
title: SparkShop /api/Common/uploadFile 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: SHOP++
published: '2024-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ca5gaUZf-Ebb1LMglHJ-N9eGrRdbhcaGiy3QnBql2CRJMUU2kSnboHbiEWLrw1AMPDJF6UukiFbwE1FdMM72ap8Qa4XPhJ3UF4FqBK6tpMLJnb1k
references: []
---

# SparkShop /api/Common/uploadFile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ca5gaUZf-Ebb1LMglHJ-N9eGrRdbhcaGiy3QnBql2CRJMUU2kSnboHbiEWLrw1AMPDJF6UukiFbwE1FdMM72ap8Qa4XPhJ3UF4FqBK6tpMLJnb1k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：SHOP++
- **收录日期**：2024-07-16
- **PoC 状态**：Not yet public

## 描述

南京星宇图科技SparkShop在版本1.1.6中发现了一个严重漏洞。该漏洞影响文件/api/Common/uploadFile的某些未知处理过程。由于参数文件操作不当，导致上传不受限制，攻击者可构造恶意请求上传webshell，执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
