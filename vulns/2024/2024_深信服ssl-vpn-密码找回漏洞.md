---
title: 深信服SSL VPN 密码找回漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: 深信服
product: ssl
published: '2024-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dSnEpz4WKWUDP-MRTt65jqSq4s6eoxNwxFsKhn-HiecmZbJdL-7BwTnn0gsrBQ4ECja29PwNJSTOIIktLTA
references:
- https://stack.chaitin.com/vuldb/detail/3fc7a5d6-ae59-408b-953a-4ce481846ace
---

# 深信服SSL VPN 密码找回漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dSnEpz4WKWUDP-MRTt65jqSq4s6eoxNwxFsKhn-HiecmZbJdL-7BwTnn0gsrBQ4ECja29PwNJSTOIIktLTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：ssl
- **收录日期**：2024-08-15
- **PoC 状态**：Not yet public

## 描述

深信服SSL VPN找回密码处存在漏洞，在设备开启找回密码功能且已获知用户账号的前提下，可能存在暴力破解验证码，从而修改用户密码的问题。该问题影响M7.1~M7.6.9R4版本

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3fc7a5d6-ae59-408b-953a-4ce481846ace
