---
title: Edraw PDF Viewer Component "pdfviewer.ocx" 任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Edraw PDF Viewer
published: '2009-06-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k0ePuBnNOU886n5OgS6nQmSWAZAy-kxvi-KXqv9lqDgw8tWKIovkavUtIADElLDrXmGFcRPh9JUtaEJ-SHCAegngnZZIDxzE8VGr5awDTdCytsRM-udt3LHa
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2009-3342
- https://cve.imfht.com/detail/CVE-2009-2169
- https://www.syue.com/News/Bug/4518.html
- https://www.exploit-db.com/exploits/8986
- https://www.wafai.cn/vulnerabilities/CVE-2009-2169
- https://www.threatquarters.com/cves/CVE-2009-2169
---

# Edraw PDF Viewer Component "pdfviewer.ocx" 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k0ePuBnNOU886n5OgS6nQmSWAZAy-kxvi-KXqv9lqDgw8tWKIovkavUtIADElLDrXmGFcRPh9JUtaEJ-SHCAegngnZZIDxzE8VGr5awDTdCytsRM-udt3LHa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Edraw PDF Viewer
- **收录日期**：2009-06-23
- **PoC 状态**：Not yet public

## 描述

Edraw PDF Viewer Component是轻型的ActiveX空间，允许应用程序显示和操作PDF文件 。 PDFVIEWER.PDFViewerCtrl.1 ActiveX控件(pdfviewer.ocx)所提供的FtpDownloadFile()方式没有正确地验证用户所提供的输入参数，如果用户受骗访问了恶意网页，就可能向系统上的任意位置下载文件 。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2009-3342
- https://cve.imfht.com/detail/CVE-2009-2169
- https://www.syue.com/News/Bug/4518.html
- https://www.exploit-db.com/exploits/8986
- https://www.wafai.cn/vulnerabilities/CVE-2009-2169
- https://www.threatquarters.com/cves/CVE-2009-2169
