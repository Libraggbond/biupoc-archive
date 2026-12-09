---
title: 福建科立讯通信指挥调度管理平台 /custom/zx/upload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 福建科立讯通信指挥调度管理平台
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IvMnDX1HFbQYpx7cCL7BbqS4TfI_5cFWVJWBiNHONndLS5qT6Tdz3xXUvMWXsfgyDMBCQ97-_EJGVutq3dkSvKAZcuTD2KFdyuKZLBfsyoSrciROBrttWSIq6NcPAj20uk1xpoYTRIzNc-92rbjyIRc
references:
- https://mrxn.net/jswz/custom-zx-upload-rce.html
---

# 福建科立讯通信指挥调度管理平台 /custom/zx/upload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IvMnDX1HFbQYpx7cCL7BbqS4TfI_5cFWVJWBiNHONndLS5qT6Tdz3xXUvMWXsfgyDMBCQ97-_EJGVutq3dkSvKAZcuTD2KFdyuKZLBfsyoSrciROBrttWSIq6NcPAj20uk1xpoYTRIzNc-92rbjyIRc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：福建科立讯通信指挥调度管理平台
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是一个专门针对通信行业的管理平台。福建科立讯通信有限公司指挥调度管理平台 custom/zx/upload.php 接口存在文件上传漏洞，未经身份认证的攻击者可通过该漏洞上传如 WebShell 等后门文件，导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/custom-zx-upload-rce.html
