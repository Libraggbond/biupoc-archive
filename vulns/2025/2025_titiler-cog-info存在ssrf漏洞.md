---
title: TiTiler /cog/info存在SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: ''
product: TiTiler
published: '2025-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wd4KZUIq7QdjbMQdPjxx7pQQYZ39FGXUY68bmJzqFF2fPPxULf8uAyEeKG7HsddxbLb5k_cUF7gEWg
references:
- https://xbow.com/blog/xbow-titiler-lfi
- https://xbow.com/blog/xbow-titiler-rce
- https://www.ddpoc.com/DVB-2025-9893.html
- https://buaq.net/go-352216.html
- https://cve.imfht.com/poc_detail/9204f879abbc9cd9a3f5147de1efe9ffac4c4007
---

# TiTiler /cog/info存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wd4KZUIq7QdjbMQdPjxx7pQQYZ39FGXUY68bmJzqFF2fPPxULf8uAyEeKG7HsddxbLb5k_cUF7gEWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：TiTiler
- **收录日期**：2025-08-11
- **PoC 状态**：Not yet public

## 描述

TiTiler存在盲态 SSRF 漏洞。该缺陷在于应用程序处理/cog/info端点中url参数的方式，这使得攻击者能够发起任意的内部或外部 HTTP 请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://xbow.com/blog/xbow-titiler-lfi
- https://xbow.com/blog/xbow-titiler-rce
- https://www.ddpoc.com/DVB-2025-9893.html
- https://buaq.net/go-352216.html
- https://cve.imfht.com/poc_detail/9204f879abbc9cd9a3f5147de1efe9ffac4c4007
