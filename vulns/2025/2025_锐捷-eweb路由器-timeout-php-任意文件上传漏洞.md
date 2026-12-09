---
title: 锐捷 EWEB路由器 timeout.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 锐捷
product: 锐捷EWB路由器
published: '2025-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B019nka1EB0QqTPLOy4in7wLVJKpBTSRZEVLyCNx-9vJsVJpgLwOgcF9Pldx69ktiD1xiQL2B1I7R0JPI1JEP1CN1BZeN-mPJR2cyROZDCpw49ft
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://ddpoc.com/DVB-2025-9003.html
- http://cn-sec.com/archives/4147832.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-fileread.html
---

# 锐捷 EWEB路由器 timeout.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B019nka1EB0QqTPLOy4in7wLVJKpBTSRZEVLyCNx-9vJsVJpgLwOgcF9Pldx69ktiD1xiQL2B1I7R0JPI1JEP1CN1BZeN-mPJR2cyROZDCpw49ft) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：锐捷EWB路由器
- **收录日期**：2025-04-24
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://ddpoc.com/DVB-2025-9003.html
- http://cn-sec.com/archives/4147832.html
- https://github.com/eeeeeeeeee-code/POC
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-patchsyslog-rce.html
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-fileread.html
