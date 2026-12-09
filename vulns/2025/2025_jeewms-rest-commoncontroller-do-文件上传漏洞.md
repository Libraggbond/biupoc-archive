---
title: JeeWMS /rest/../commonController.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: jeewms
product: JeeWMS
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WIix621_EnnkI-8GualuVh6iHfHAIT2jBzmGuqHmDJfBHt2MIRrFE-zXcfJw_sz8bo8wyvd0wHLHaORWtzGTkee8JxZpqSf8RZWlRxeTcMo_
references:
- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcommonController.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18745926
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTZ7
- https://axsec.blog.csdn.net/article/details/145476229
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://github.com/advisories/GHSA-7ph9-4h47-rqx5
- https://cn-sec.com/archives/3798173.html
---

# JeeWMS /rest/../commonController.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WIix621_EnnkI-8GualuVh6iHfHAIT2jBzmGuqHmDJfBHt2MIRrFE-zXcfJw_sz8bo8wyvd0wHLHaORWtzGTkee8JxZpqSf8RZWlRxeTcMo_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：JeeWMS
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是一款企业应用系统。在其 commonController 的 parserXml 方法中，攻击者可以通过上传特制的 JSP 文件，执行恶意代码，从而实现远程代码执行，可能导致敏感信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcommonController.do%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18745926
- https://mrxn.net/jswz/JeeWMS-commonController-upload-rce.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTZ7
- https://axsec.blog.csdn.net/article/details/145476229
- https://mrxn.net/jswz/JeeWMS-iconController-upload-rce.html
- https://github.com/advisories/GHSA-7ph9-4h47-rqx5
- https://cn-sec.com/archives/3798173.html
