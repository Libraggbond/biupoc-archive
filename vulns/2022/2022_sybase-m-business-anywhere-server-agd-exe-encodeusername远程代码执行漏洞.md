---
title: Sybase M-Business Anywhere Server agd.exe encodeUsername远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Sybase M-Business Anywhere Server
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FThWGlVpi_fZXnly9eNrpV9BW0Ccy43Gyov619uRx1JKqUjw23jvbrgg66vTagb51rj-Duag_aVlFyggm-DeDPWp0GV84W1OwdQdBnFjZ5YUaMWmCae6r0bHkV_jwlN72Mty9Vt-hwCcLN4
references:
- https://www.zerodayinitiative.com/advisories/ZDI-11-155/
- https://seclists.org/fulldisclosure/2011/May/208
- https://www.zerodayinitiative.com/advisories/published/2011/
- https://lists.openwall.net/bugtraq/2011/05/
- https://www.nsfocus.net/vulndb/16815
- https://seclists.org/bugtraq/2011/May/date.html
---

# Sybase M-Business Anywhere Server agd.exe encodeUsername远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FThWGlVpi_fZXnly9eNrpV9BW0Ccy43Gyov619uRx1JKqUjw23jvbrgg66vTagb51rj-Duag_aVlFyggm-DeDPWp0GV84W1OwdQdBnFjZ5YUaMWmCae6r0bHkV_jwlN72Mty9Vt-hwCcLN4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Sybase M-Business Anywhere Server
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Sybase M-Business Anywhere中存在远程代码执行漏洞。该漏洞存在于监听TCP端口80和443的agd.exe组件中。当调用agd!encodeUsername时，程序会在堆上创建100字节的缓冲区，然后盲目地复制用户提供的数据到固定长度的缓冲区中，而没有验证该缓冲区是否大小合适。远程攻击者可以利用该漏洞在SYSTEM用户环境下注入任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-11-155/
- https://seclists.org/fulldisclosure/2011/May/208
- https://www.zerodayinitiative.com/advisories/published/2011/
- https://lists.openwall.net/bugtraq/2011/05/
- https://www.nsfocus.net/vulndb/16815
- https://seclists.org/bugtraq/2011/May/date.html
