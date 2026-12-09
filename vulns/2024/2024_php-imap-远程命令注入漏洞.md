---
title: PHP imap 远程命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: php
product: PHP
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mwmHxpcbjK6wtnrlpktH42z6Rzb3hGmFw9Mzk6Sa5ZMSiljACE3yed-WaA4CSMK5j6ZVhryhkb1AjYBG
references: []
---

# PHP imap 远程命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mwmHxpcbjK6wtnrlpktH42z6Rzb3hGmFw9Mzk6Sa5ZMSiljACE3yed-WaA4CSMK5j6ZVhryhkb1AjYBG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：PHP
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

Ubuntu 以及 Debian中PHP imap_open 函数存在远程命令注入漏洞。该漏洞是由于应用程序未对用户数据做有效的验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
