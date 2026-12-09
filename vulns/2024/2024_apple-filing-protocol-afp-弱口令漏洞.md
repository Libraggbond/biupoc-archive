---
title: Apple Filing Protocol(AFP) 弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: apple
product: Apple Filing Protocol
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uDWmJ5MIkytO_s9HUxQeVCtHkahcqdlXEPtQ9z2Ote6GG7Z9w3bfi1uAnG-e2MiFsUFaGBsc_VOfv91muPhT-TjahQ
references:
- https://stack.chaitin.com/vuldb/detail/52b0986b-7cf0-4130-bcba-c9f951c2c3f5
---

# Apple Filing Protocol(AFP) 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uDWmJ5MIkytO_s9HUxQeVCtHkahcqdlXEPtQ9z2Ote6GG7Z9w3bfi1uAnG-e2MiFsUFaGBsc_VOfv91muPhT-TjahQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Apple Filing Protocol
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

AFP协议也称Apple文件协议、Apple归档协议，以前称为AppleTalk Filing Protocol，它是一个专有网络协议，并且是Apple File Service的一部分，为macOS和经典Mac OS提供文件服务。当攻击者通过弱口令漏洞获取到该服务的账户后，可对该服务上全部文件进行增删改查等敏感操作，导致数据泄露、丢失。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/52b0986b-7cf0-4130-bcba-c9f951c2c3f5
