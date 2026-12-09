---
title: 杭州吉拉科技精益价值流管理系统 AjaxHandler.ashx 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 杭州吉拉科技精益价值流管理系统
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XCe3sjF617oy9r5DFCoFy0iJBpWMMxPNYR9QUt5-W46fSV0bFHhXElW5QYMbRVcOPxHfXHi8YX-7-Hb9ab3t6kgsQy_u9eMA28DtedY2LmxxxoxWUAmGKQz1jaaigSjUXT3kAYL_DIATLc-qdlsK3mt4
references:
- https://www.secevery.com/toBugInfo?id=1895386042997719041
---

# 杭州吉拉科技精益价值流管理系统 AjaxHandler.ashx 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XCe3sjF617oy9r5DFCoFy0iJBpWMMxPNYR9QUt5-W46fSV0bFHhXElW5QYMbRVcOPxHfXHi8YX-7-Hb9ab3t6kgsQy_u9eMA28DtedY2LmxxxoxWUAmGKQz1jaaigSjUXT3kAYL_DIATLc-qdlsK3mt4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：杭州吉拉科技精益价值流管理系统
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1895386042997719041
