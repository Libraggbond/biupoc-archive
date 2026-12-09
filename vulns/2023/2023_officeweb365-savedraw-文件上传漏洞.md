---
title: OfficeWeb365 SaveDraw 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: OfficeWeb365
published: '2023-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bvinkliWu5gYGscNxcwlxCTuM9br3FuALgc1r94c6swifbthK1KXuSY-VzV1hkQaxLZ_CWJXZ6fowl5NFVQu5q1evw
references:
- https://gobysec.net/updates#OfficeWeb365
---

# OfficeWeb365 SaveDraw 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bvinkliWu5gYGscNxcwlxCTuM9br3FuALgc1r94c6swifbthK1KXuSY-VzV1hkQaxLZ_CWJXZ6fowl5NFVQu5q1evw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：OfficeWeb365
- **收录日期**：2023-08-17
- **PoC 状态**：Not yet public

## 描述

OfficeWeb365 是专注于 Office 文档在线预览及PDF文档在线预览云服务，包括 Microsoft Word 文档在线预览、Excel 表格在线预览、Powerpoint 演示文档在线预览，WPS 文字处理、WPS 表格、WPS 演示及 Adobe PDF 文档在线预览。OfficeWeb365 存在文件上传漏洞，攻击者可通过该漏洞直接上传一个 webshell 到服务器上，获取服务器权限，进⽽控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#OfficeWeb365
