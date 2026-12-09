---
title: Windows Network File System 信息泄露漏洞
cve: ''
severity: ''
type: Info-Disclosure
vendor: microsoft
product: Windows
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t1UyCj3W0vK0DYESLOZznyOIKDwD-XpGmthvip-4dzjCJW_XV1gO5gHyWePHeNN2wMmJ6VndOdDMY41osATcDz4500MDYjqpqQ
references: []
---

# Windows Network File System 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t1UyCj3W0vK0DYESLOZznyOIKDwD-XpGmthvip-4dzjCJW_XV1gO5gHyWePHeNN2wMmJ6VndOdDMY41osATcDz4500MDYjqpqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：Info-Disclosure
- **影响产品**：Windows
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

Windows Network File System存在信息泄露漏洞，此漏洞是由于nfssvr读取程序无法处理由客户端控制并包含在响应包中的最大计算机名和辅助GUID值导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
