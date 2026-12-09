---
title: Netgate PfSense diag_packet_capture.php 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: ''
product: pfSense
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2SyX3zER9bqWAHcF9p4i8yJfE2fZAB3vSWEIWE_uAfypXipgT4gGW7mSXJEXt4d5vNACBMMMxYOZ0DTfyu2FqrRIBZSQSb_Q3KWcXqPCtIPNXXj05g
references: []
---

# Netgate PfSense diag_packet_capture.php 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2SyX3zER9bqWAHcF9p4i8yJfE2fZAB3vSWEIWE_uAfypXipgT4gGW7mSXJEXt4d5vNACBMMMxYOZ0DTfyu2FqrRIBZSQSb_Q3KWcXqPCtIPNXXj05g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：pfSense
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

Netgate PfSense存在命令注入漏洞。此漏洞是由于diag_packet_capture.php对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
