---
title: FFmpeg mov_read_keys 整数溢出漏洞
cve: ''
severity: 中危
type: Overflow
vendor: ''
product: FFmpeg
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tz7p4HG_9-kyHE2RYqi7fF4OjMs6dDzqQDFPlACJ24kBRfLahA4OfAM-Ebx3fREC72iN3roDAe3SXZsU09Txs-oZ
references: []
---

# FFmpeg mov_read_keys 整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tz7p4HG_9-kyHE2RYqi7fF4OjMs6dDzqQDFPlACJ24kBRfLahA4OfAM-Ebx3fREC72iN3roDAe3SXZsU09Txs-oZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Overflow
- **影响产品**：FFmpeg
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

FFmpeg存在整数溢出漏洞，此漏洞是由于mov_read_keys()函数处理恶意媒体文件中keys原子的entry_count值时存在整数溢出导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
