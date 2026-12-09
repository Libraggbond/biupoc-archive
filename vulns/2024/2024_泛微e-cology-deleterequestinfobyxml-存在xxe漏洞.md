---
title: 泛微E-Cology deleteRequestInfoByXml 存在XXE漏洞
cve: ''
severity: 中危
type: XML注入
vendor: 泛微
product: 泛微E-Cology
published: '2024-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KhGYTYgKH6nuvKrURWq4xcuKEpIz7_gcBi0JC_-nD18KVm59RLsfuzxhPjWFNagE_9Eb4cAOQ_-qE-Rcmcr893lLq9K1eH3-2tPZkzxMxPY
references: []
---

# 泛微E-Cology deleteRequestInfoByXml 存在XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KhGYTYgKH6nuvKrURWq4xcuKEpIz7_gcBi0JC_-nD18KVm59RLsfuzxhPjWFNagE_9Eb4cAOQ_-qE-Rcmcr893lLq9K1eH3-2tPZkzxMxPY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XML注入
- **影响产品**：泛微E-Cology
- **收录日期**：2024-08-04
- **PoC 状态**：Not yet public

## 描述

泛微e-cology某处功能点最初针对用户输入的过滤不太完善，导致在处理用户输入时可触发XXE。后续修复规则依旧可被绕过，本次漏洞即为之前修复规则的绕过。攻击者可利用该漏洞列目录、读取文件，甚至可能获取应用系统的管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
