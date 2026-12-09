---
title: 青之LIMS BatchDownloadPdf存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 青之LIMS
published: '2026-04-21'
poc: Public
language: http
source: https://www.ddpoc.com/DVB-2026-11125.html
biupoc_url: https://poc.biu.life/ti/Z25kf6wbJlJkAknLGVcO8Ze6TSbmCJvGQjm4VfIj_PNB4u64bgcXma_ktVwt-H1CL5alrCskoaVR5ED0Fnrg70gbZGm5v1aA0u5MvlMtaWkKG4aQ
references:
- https://www.ddpoc.com/DVB-2026-11125.html
- http://wiki.tidesec.com/log
---

# 青之LIMS BatchDownloadPdf存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z25kf6wbJlJkAknLGVcO8Ze6TSbmCJvGQjm4VfIj_PNB4u64bgcXma_ktVwt-H1CL5alrCskoaVR5ED0Fnrg70gbZGm5v1aA0u5MvlMtaWkKG4aQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：青之LIMS
- **收录日期**：2026-04-21
- **PoC 状态**：Public

## 描述

青之LIMS BatchDownloadPdf存在任意文件读取漏洞，未经授权的攻击者可通过该漏洞获取服务器敏感文件信息。

## PoC

```http
https://trap.biu.life/intelligence/69e7540c927d7647322cb22b
```

独立文件：[`pocs/2026/2026_青之lims-batchdownloadpdf存在任意文件读取漏洞.http`](../../pocs/2026/2026_青之lims-batchdownloadpdf存在任意文件读取漏洞.http)


## 参考链接

- https://www.ddpoc.com/DVB-2026-11125.html
- http://wiki.tidesec.com/log
