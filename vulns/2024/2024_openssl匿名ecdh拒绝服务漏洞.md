---
title: OpenSSL匿名ECDH拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: ssl
published: '2024-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ngSgoSLrf_RQjypVNLqyrqsf3oyfFvEaD2fsTxsNtnpT32MBuFgadBO1ItWGSC-Iq6-ORrM4F0IaDukvHwQ
references: []
---

# OpenSSL匿名ECDH拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ngSgoSLrf_RQjypVNLqyrqsf3oyfFvEaD2fsTxsNtnpT32MBuFgadBO1ItWGSC-Iq6-ORrM4F0IaDukvHwQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：ssl
- **收录日期**：2024-06-13
- **PoC 状态**：Not yet public

## 描述

OpenSSL中存在拒绝服务漏洞。该漏洞是由于在使用匿名ECDH加密套件处理握手消息时对空指针进行解引用导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
