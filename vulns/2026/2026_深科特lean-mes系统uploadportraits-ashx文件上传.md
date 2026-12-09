---
title: 深科特LEAN MES系统UploadPortraits.ashx文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/50aLlVwF9bk7qkU1nGOuyupczJ4TnrD-ZH1ymReRAQJhGG48oHFEtyBmzWf89fZckQyNlf0YKHNEDcn3y-ffvRSynh9jI8xZiBPZ5O2eSeDP_w
references:
- https://mrxn.net/jswz/lean-mes-UploadPortraits-fileupload-rce.html
- https://cn-sec.com/archives/5129352.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- http://cn-sec.com/archives/tag/ashx
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://www.ddpoc.com/DVB-2026-11035.html
---

# 深科特LEAN MES系统UploadPortraits.ashx文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/50aLlVwF9bk7qkU1nGOuyupczJ4TnrD-ZH1ymReRAQJhGG48oHFEtyBmzWf89fZckQyNlf0YKHNEDcn3y-ffvRSynh9jI8xZiBPZ5O2eSeDP_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-03-21
- **PoC 状态**：Not yet public

## 描述

由于UploadPortraits.cs未对文件后缀名进行校验，从而导致任意文件上传文件上传RCE漏洞，攻击者可通过上传恶意文件导致服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-UploadPortraits-fileupload-rce.html
- https://cn-sec.com/archives/5129352.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- http://cn-sec.com/archives/tag/ashx
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://www.ddpoc.com/DVB-2026-11035.html
