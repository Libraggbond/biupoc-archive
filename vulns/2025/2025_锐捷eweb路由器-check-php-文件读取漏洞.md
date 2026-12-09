---
title: 锐捷EWEB路由器 /check.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷EWEB
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/klim-Zwj7w0IWbAKSB3bx1jZZeKs9REaSVR7GDZHKd9irYH6rvluyNfW5BsgUJbEQjqqKajTEH5iELvlMK8a4fDYRDxIUY5xkIByLg
references:
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
- https://www.ddpoc.com/DVB-2023-5798.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://cn-sec.com/archives/3986364.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://mrxn.net/jswz/ruijieweb-common-fileread.html
- https://mrxn.net/jswz/ruijieweb-download-fileread.html
- https://cn-sec.com/archives/3989307.html
---

# 锐捷EWEB路由器 /check.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/klim-Zwj7w0IWbAKSB3bx1jZZeKs9REaSVR7GDZHKd9irYH6rvluyNfW5BsgUJbEQjqqKajTEH5iELvlMK8a4fDYRDxIUY5xkIByLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷EWEB
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

锐捷EWEB网管系统存在文件读取漏洞，攻击者可以通过发送特制的请求，利用该漏洞读取服务器上的任意文件，例如敏感配置文件或系统文件，从而导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://www.secevery.com/toBugInfo?id=1915321044627668994
- https://www.ddpoc.com/DVB-2023-5798.html
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://cn-sec.com/archives/3986364.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://mrxn.net/jswz/ruijieweb-common-fileread.html
- https://mrxn.net/jswz/ruijieweb-download-fileread.html
- https://cn-sec.com/archives/3989307.html
