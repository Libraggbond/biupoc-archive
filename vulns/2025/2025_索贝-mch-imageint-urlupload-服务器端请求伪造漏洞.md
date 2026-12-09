---
title: 索贝 /mch/ImageInt/urlUpload 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: 索贝
product: 索贝
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/13NiQeMe4tpJKS4BnvF-SfYif_5Q1Vu1HoLb3-EkH01JvGtFn2p8D6BMJf6DfyFoC7TTpeL6bHasi6vc00wZWRCtwm_hqjLSUKRtAayASdfRRmIxHP-GIw
references:
- https://mrxn.net/jswz/sobey-ImageInt-urlUpload.html
---

# 索贝 /mch/ImageInt/urlUpload 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/13NiQeMe4tpJKS4BnvF-SfYif_5Q1Vu1HoLb3-EkH01JvGtFn2p8D6BMJf6DfyFoC7TTpeL6bHasi6vc00wZWRCtwm_hqjLSUKRtAayASdfRRmIxHP-GIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：索贝
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

索贝是一款广泛应用于媒体行业的内容管理系统。该漏洞存在于 Sobey 的 /sobey-mchEditor/js/..;/mch/ImageInt/urlUpload 功能中，攻击者可以通过构造恶意的 URL 利用 SSRF 漏洞发送任意请求，可能导致敏感信息泄露。此外，该漏洞还可能被利用进行拒绝服务攻击，影响系统的正常运行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-ImageInt-urlUpload.html
