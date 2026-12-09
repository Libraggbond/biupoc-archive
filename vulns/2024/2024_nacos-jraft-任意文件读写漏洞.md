---
title: Nacos Jraft 任意文件读写漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: alibaba
product: Nacos
published: '2024-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zqjv-WcCSNw0t8Z0nuLxv_fA15xk4xpSCk5Qcct4Eufk2Bge_5XOmN6o7nJyq0g0C-Zac0YjOkmx1KXs-fcQ
references: []
---

# Nacos Jraft 任意文件读写漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zqjv-WcCSNw0t8Z0nuLxv_fA15xk4xpSCk5Qcct4Eufk2Bge_5XOmN6o7nJyq0g0C-Zac0YjOkmx1KXs-fcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Nacos
- **收录日期**：2024-08-26
- **PoC 状态**：Not yet public

## 描述

Nacos任意文件读写漏洞存在于Nacos Jraft端口，且需要开启集群模式下，对集群模式中的leader服务发送Jraft数据可进行任意文件读写操作，部分场景下深入利用可导致机器失陷被控等问题。https://nacos.io/blog/announcement-nacos-security-problem-file/

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
