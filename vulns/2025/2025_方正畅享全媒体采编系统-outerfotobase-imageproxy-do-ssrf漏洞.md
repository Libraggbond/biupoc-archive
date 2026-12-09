---
title: 方正畅享全媒体采编系统 outerfotobase/imageProxy.do SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: 方正
product: 方正畅享全媒体采编系统
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QKDbw1sJFu68ajzLAsrnsUsVbfVkh_ECbNQs_pUw7lKF16Wevah1ViKm61yGnjvUotcr3J_d4oz8xUzxbMC3VKQvvdJG2qUYcd_Ww-23nYysEfJ7sdRcDtw__2SJjwqTN9CZ
references:
- https://www.secevery.com/toBugInfo?id=1875133730320596993
---

# 方正畅享全媒体采编系统 outerfotobase/imageProxy.do SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QKDbw1sJFu68ajzLAsrnsUsVbfVkh_ECbNQs_pUw7lKF16Wevah1ViKm61yGnjvUotcr3J_d4oz8xUzxbMC3VKQvvdJG2qUYcd_Ww-23nYysEfJ7sdRcDtw__2SJjwqTN9CZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：方正畅享全媒体采编系统
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

SSRF漏洞，即服务器端请求伪造漏洞，是由于服务器端应用程序在处理客户端请求时，未正确验证和过滤URL参数，导致攻击者可以通过构造特定的URL参数，使服务器发起到内部网络或本地的请求。这种漏洞允许攻击者获取内部服务的敏感信息，执行内部网络扫描，甚至可能触发内部服务的漏洞，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1875133730320596993
