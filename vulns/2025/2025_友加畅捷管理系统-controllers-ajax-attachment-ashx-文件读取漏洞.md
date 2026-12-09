---
title: 友加畅捷管理系统 /Controllers/ajax/Attachment.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 友加畅捷
product: 友加畅捷管理系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ghm1JLC0vyeM6w7BWuESMjD5ujbZ2MOHGTH8sw8-5ItjprX6w6IImHKpWvaHLygjGOPDllfIf-iTr6XPiNYTLCyj_cbPiWg5OkI-rjkCVOEMi3TPrgiD0mr6j77E3h712bTgfIER0OI
references:
- https://mrxn.net/jswz/youjiasoft-Attachment-file-read.html
- https://www.gm7.org/archives/19506
- https://mrxn.net/jswz/youjiasoft-downloadfile-file-read.html
- https://www.gm7.org/archives/18690
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- http://cn-sec.com/archives/4727577.html
- https://www.wlaqsys.com/archives/12830
---

# 友加畅捷管理系统 /Controllers/ajax/Attachment.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ghm1JLC0vyeM6w7BWuESMjD5ujbZ2MOHGTH8sw8-5ItjprX6w6IImHKpWvaHLygjGOPDllfIf-iTr6XPiNYTLCyj_cbPiWg5OkI-rjkCVOEMi3TPrgiD0mr6j77E3h712bTgfIER0OI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：友加畅捷管理系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

友加畅捷U Plus 是一款面向预算有限、对信息化需求快速、功能覆盖完整的中小企业的进销存软件。友加畅捷 U Plus Attachment.ashx 接口存在任意文件下载漏洞。未经授权的远程攻击者可以利用该漏洞，造成敏感信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/youjiasoft-Attachment-file-read.html
- https://www.gm7.org/archives/19506
- https://mrxn.net/jswz/youjiasoft-downloadfile-file-read.html
- https://www.gm7.org/archives/18690
- https://mrxn.net/jswz/youjiasoft-ReportDesign-RepFile-fileread.html
- http://cn-sec.com/archives/4727577.html
- https://www.wlaqsys.com/archives/12830
