---
title: 方正畅享全媒体采编系统 addOrUpdateOrg XXE漏洞
cve: ''
severity: 高危
type: XXE
vendor: 方正
product: 方正畅享全媒体采编系统
published: '2024-10-09 14:57:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sozKDFrt72db-10kQS_TV1V8iCDmfMgILNSO7oQ2tLvT9-wbFWZaFhShPNog5n5fapKwE_zA4Oq5017Ygxe7HhGSaj3ReScYA-VXJmyIeKIvv2V7vg
references:
- https://stack.chaitin.com/vuldb/detail/9dfee2ce-cdd4-4974-8a6f-eb22ba2238bf
---

# 方正畅享全媒体采编系统 addOrUpdateOrg XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sozKDFrt72db-10kQS_TV1V8iCDmfMgILNSO7oQ2tLvT9-wbFWZaFhShPNog5n5fapKwE_zA4Oq5017Ygxe7HhGSaj3ReScYA-VXJmyIeKIvv2V7vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：方正畅享全媒体采编系统
- **收录日期**：2024-10-09 14:57:07
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9dfee2ce-cdd4-4974-8a6f-eb22ba2238bf
