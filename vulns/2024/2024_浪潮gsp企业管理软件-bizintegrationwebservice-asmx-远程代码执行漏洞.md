---
title: 浪潮GSP企业管理软件 bizintegrationwebservice.asmx 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 浪潮
product: 浪潮GSP企业 管理 软件
published: '2024-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sFD6rXIrnuYA1SnnpJDcVYvA_qvik0nBKlY4BagPLzFpxvWlysG0Ri_QzJc3GO1LX6MPyjy9cZtxHX8QZHRP0h0yAOfg9S5cuYyvPV_vZ_ypZr7ZXFTGZ3JJydPxv3yJe1y8jo83Ltlj32d8JQ
references:
- https://stack.chaitin.com/vuldb/detail/a7a8c31f-6472-47fc-be0d-ac04786b5e7c
---

# 浪潮GSP企业管理软件 bizintegrationwebservice.asmx 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sFD6rXIrnuYA1SnnpJDcVYvA_qvik0nBKlY4BagPLzFpxvWlysG0Ri_QzJc3GO1LX6MPyjy9cZtxHX8QZHRP0h0yAOfg9S5cuYyvPV_vZ_ypZr7ZXFTGZ3JJydPxv3yJe1y8jo83Ltlj32d8JQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：浪潮GSP企业 管理 软件
- **收录日期**：2024-07-22
- **PoC 状态**：Not yet public

## 描述

浪潮GSP企业管理软件的 bizintegrationwebservice.asmx 接口存在远程代码执行漏洞。攻击者可以通过构造特定的SOAP请求在目标系统上执行任意命令，从而获得系统的完全控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a7a8c31f-6472-47fc-be0d-ac04786b5e7c
