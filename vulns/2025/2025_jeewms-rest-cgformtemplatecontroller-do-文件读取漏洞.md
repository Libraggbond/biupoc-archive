---
title: JeeWMS /rest/../cgformTemplateController.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: jeewms
product: JeeWMS
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KqLYfE4Op10KVamBnufTBkGKMY9fDDFdTgIdwa6IBn_W8V-oh1NutRfxZZvX51OqvUKSNFxeKHDj9a_FU6lNXDne0yJyOlwMt5N7HTwf0HzQarZTT7J9yG0
references:
- https://mrxn.net/jswz/JeeWMS-cgformTemplateController-showPic-fileread.html
- https://download.csdn.net/blog/column/12845133/145478786
- https://github.com/advisories/GHSA-q765-jvvr-jmgw
- https://www.sentinelone.com/vulnerability-database/cve-2025-5385/
- https://vuldb.com/?id.310678
- https://axsec.blog.csdn.net/article/details/145478786
- https://mrxn.net/record/202505
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
---

# JeeWMS /rest/../cgformTemplateController.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KqLYfE4Op10KVamBnufTBkGKMY9fDDFdTgIdwa6IBn_W8V-oh1NutRfxZZvX51OqvUKSNFxeKHDj9a_FU6lNXDne0yJyOlwMt5N7HTwf0HzQarZTT7J9yG0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：JeeWMS
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统。该漏洞存在于 JeeWMS 的 AuthInterceptor 类和 cgformTemplateController 接口中，攻击者可以通过构造恶意请求绕过路径检查，并利用 showPic 接口下载任意文件。此漏洞允许未经授权的攻击者读取系统中的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-cgformTemplateController-showPic-fileread.html
- https://download.csdn.net/blog/column/12845133/145478786
- https://github.com/advisories/GHSA-q765-jvvr-jmgw
- https://www.sentinelone.com/vulnerability-database/cve-2025-5385/
- https://vuldb.com/?id.310678
- https://axsec.blog.csdn.net/article/details/145478786
- https://mrxn.net/record/202505
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://app.opencve.io/cve/?vendor=huayi-tec&product=jeewms
