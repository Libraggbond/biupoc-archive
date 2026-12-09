---
title: 用友U8 Cloud /ESBInvokerServlet 反序化代码执行漏洞
cve: ''
severity: 严重
type: 命令执行,代码执行,HW-2024
vendor: 用友
product: 用友U8 Cloud
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2WZkzwxO4wxc2qmDjFn6ygzowoy1TJ3p4EpMAv3yciJZr2CnQNT2TWrxvfQ8Nna8G59ltX5kUCQIPnAQ-KlGL5Bp7K2igilA1dRPJHVjlt4qD8BidL9vMA
references: []
---

# 用友U8 Cloud /ESBInvokerServlet 反序化代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2WZkzwxO4wxc2qmDjFn6ygzowoy1TJ3p4EpMAv3yciJZr2CnQNT2TWrxvfQ8Nna8G59ltX5kUCQIPnAQ-KlGL5Bp7K2igilA1dRPJHVjlt4qD8BidL9vMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,代码执行,HW-2024
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

Cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。用友U8 Cloud存在反序列化漏洞，系统未将用户传入的序列化数据进行过滤就直接执行反序列化操作，结合系统本身存在的反序列化利用链，最终造成远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
