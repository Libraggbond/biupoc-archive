---
title: 汉王e脸通综合管理平台 monadFileUpload.do 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-10 16:57:32'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cS-7ejRVjZQ3ySVGRxTIaqVsK_M_B2hL-xGJa-s7zQRjQ9xEzmsNdLKvbuFPrlT9HJQBQOFuSJaEfzfJuQLgMXXyxfiy82kGCjHw7fNaqPFDcOXISDBRKx5WEpstpbg5IQ5rjFoO
references:
- https://mrxn.net/jswz/hanvon-efacego-monadFileUpload-upload-rce.html
- https://cn-sec.com/archives/4979893.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/archives/11685
- https://www.ddpoc.com/DVB-2025-9625.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 汉王e脸通综合管理平台 monadFileUpload.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cS-7ejRVjZQ3ySVGRxTIaqVsK_M_B2hL-xGJa-s7zQRjQ9xEzmsNdLKvbuFPrlT9HJQBQOFuSJaEfzfJuQLgMXXyxfiy82kGCjHw7fNaqPFDcOXISDBRKx5WEpstpbg5IQ5rjFoO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-10 16:57:32
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-monadFileUpload-upload-rce.html
- https://cn-sec.com/archives/4979893.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/archives/11685
- https://www.ddpoc.com/DVB-2025-9625.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
