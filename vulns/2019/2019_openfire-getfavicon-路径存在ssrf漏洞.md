---
title: Openfire /getFavicon 路径存在SSRF漏洞
cve: ''
severity: 高危
type: SSRF
vendor: igniterealtime
product: Openfire
published: '2019-10-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D6IfUxZXrJlcrJ7N3M9b0mP7DmrfyGB0q2_cIA3wcZN6HI-ST--W8mTHFKRZfHGRJAGAA3AcmCrCY1mCaxqxHmL_Ro-tcA
references: []
---

# Openfire /getFavicon 路径存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D6IfUxZXrJlcrJ7N3M9b0mP7DmrfyGB0q2_cIA3wcZN6HI-ST--W8mTHFKRZfHGRJAGAA3AcmCrCY1mCaxqxHmL_Ro-tcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：Openfire
- **收录日期**：2019-10-24
- **PoC 状态**：Not yet public

## 描述

A Server Side Request Forgery (SSRF) vulnerability in FaviconServlet.java in Ignite Realtime Openfire through 4.4.2 allows attackers to send arbitrary HTTP GET requests.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
