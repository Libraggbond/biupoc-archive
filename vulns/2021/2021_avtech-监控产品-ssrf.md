---
title: AVTECH 监控产品-SSRF
cve: ''
severity: 中危
type: SSRF
vendor: ''
product: AVTECH
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RwOhBm4fzWctTnX_keLbAtuUXDkPJyUMtCKQEHj_sWVMLZnqNGd98zg_0m4WGb6VxQ
references:
- https://www.ddpoc.com/DVB-2021-36.html
---

# AVTECH 监控产品-SSRF

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RwOhBm4fzWctTnX_keLbAtuUXDkPJyUMtCKQEHj_sWVMLZnqNGd98zg_0m4WGb6VxQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：AVTECH
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】AVTECH视频监控产品 【漏洞描述】AVTECH视频监控产品的Search.cgi未经授权访问，通过修改ip、端口和queryb64str参数，攻击者能够执行任意的HTTP请求无认证的通过DVR设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-36.html
