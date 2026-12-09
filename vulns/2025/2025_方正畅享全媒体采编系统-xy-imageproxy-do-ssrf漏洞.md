---
title: 方正畅享全媒体采编系统 xy/imageProxy.do SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: 方正
product: 方正畅享全媒体采编系统
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lDFJJvIJmQHzCU4pBC0i-euV2vgGjpxP5iBmObM_ZwqYx-jfU6fSi8GugeT4kvH6YnXfEMCcy4s8kv3DTT_izEjLbetV1ceKqB7_S6acXqvLmjOyj8eddA
references:
- https://www.secevery.com/toBugInfo?id=1875330020312662017
- https://www.secevery.com/toBugInfo?id=1875133730320596993
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://avd.aliyun.com/high-risk/list?page=4
---

# 方正畅享全媒体采编系统 xy/imageProxy.do SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lDFJJvIJmQHzCU4pBC0i-euV2vgGjpxP5iBmObM_ZwqYx-jfU6fSi8GugeT4kvH6YnXfEMCcy4s8kv3DTT_izEjLbetV1ceKqB7_S6acXqvLmjOyj8eddA) ｜ 归档时间：2026-12-09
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

- https://www.secevery.com/toBugInfo?id=1875330020312662017
- https://www.secevery.com/toBugInfo?id=1875133730320596993
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://avd.aliyun.com/high-risk/list?page=4
