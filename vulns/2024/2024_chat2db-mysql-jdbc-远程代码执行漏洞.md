---
title: Chat2DB Mysql JDBC 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: oracle
product: Chat2DB
published: '2024-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xkewiyPV3w9mN6e6ApPKKSA1WJ-pdLzy_T3h3UCpebEg7cU8cZG3oPcKmLxLzwkwq--umS4v6VP7_Sf8vX6b0hHsSdMM7Q
references:
- https://stack.chaitin.com/vuldb/detail/2977a415-b8ef-4990-b2de-7845f12c6414
---

# Chat2DB Mysql JDBC 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xkewiyPV3w9mN6e6ApPKKSA1WJ-pdLzy_T3h3UCpebEg7cU8cZG3oPcKmLxLzwkwq--umS4v6VP7_Sf8vX6b0hHsSdMM7Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Chat2DB
- **收录日期**：2024-04-22
- **PoC 状态**：Not yet public

## 描述

Chat2DB Mysql数据库的最新驱动存在安全漏洞，如果连接字符串可控，攻击者可以利用该漏洞执行任意命令获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2977a415-b8ef-4990-b2de-7845f12c6414
