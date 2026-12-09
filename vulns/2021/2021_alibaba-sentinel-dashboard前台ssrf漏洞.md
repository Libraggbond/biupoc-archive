---
title: Alibaba Sentinel-Dashboard前台SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: hashicorp
product: Alibaba Sentinel
published: '2021-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ROE28rV0ZbLJ9pHPK1iZA1o-rPDhuWMtFR2BorritriP2AgBYPMukuahfkbZRqOMe2xRLum4sbVT4xyosS5iM14vXA
references:
- https://www.ddpoc.com/DVB-2021-3037.html
---

# Alibaba Sentinel-Dashboard前台SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ROE28rV0ZbLJ9pHPK1iZA1o-rPDhuWMtFR2BorritriP2AgBYPMukuahfkbZRqOMe2xRLum4sbVT4xyosS5iM14vXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：Alibaba Sentinel
- **收录日期**：2021-11-18
- **PoC 状态**：Not yet public

## 描述

Alibaba开源限流熔断组件Sentinel中的管控平台sentinel-dashboard存在认证前SSRF漏洞，恶意用户无需认证即可通过该接口进行SSRF攻击

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3037.html
