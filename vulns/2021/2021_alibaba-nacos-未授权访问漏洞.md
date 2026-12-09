---
title: Alibaba Nacos 未授权访问漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: alibaba
product: Alibaba Nacos
published: '2021-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GdC_5tY0xQJ-avGat00qlGwp0MFIlf33DA9ZGK2TpQKkR59vCiMc6dsm9Obk_M-K6ym6hBUixVvJoVsz3I8
references:
- https://www.ddpoc.com/DVB-2021-2274.html
---

# Alibaba Nacos 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GdC_5tY0xQJ-avGat00qlGwp0MFIlf33DA9ZGK2TpQKkR59vCiMc6dsm9Obk_M-K6ym6hBUixVvJoVsz3I8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Alibaba Nacos
- **收录日期**：2021-01-22
- **PoC 状态**：Not yet public

## 描述

Alibaba Nacos 存在一个由于不当处理User-Agent导致的未授权访问漏洞 。通过该漏洞，攻击者可以进行任意操作，包括创建新用户并进行登录后操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2274.html
