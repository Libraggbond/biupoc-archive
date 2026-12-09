---
title: 国威 IP 数字语音系统 /jsrpc/ajax_server.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,HW-2025,AI
vendor: ''
product: 国威IP数字语音系统
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vt132O9Xk81F7u0o-PMKEQZ9vMr2i_CPjR_AnIOdmjH4F4jW8gzk6r7gMlueIylmnCW_3DdpPxf6pXK6h7RmnSBGdNbyLSH52CqTYVPGDj4D8k1bdsnbnANB_qEMmo4MeA
references:
- https://nosec.org/m/share/5890.html
---

# 国威 IP 数字语音系统 /jsrpc/ajax_server.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vt132O9Xk81F7u0o-PMKEQZ9vMr2i_CPjR_AnIOdmjH4F4jW8gzk6r7gMlueIylmnCW_3DdpPxf6pXK6h7RmnSBGdNbyLSH52CqTYVPGDj4D8k1bdsnbnANB_qEMmo4MeA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,HW-2025,AI
- **影响产品**：国威IP数字语音系统
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

国威 IP 数字语音系统是一款提供语音通信服务的数字化解决方案。该系统的 /jsrpc/ajax_server.php 接口存在命令执行漏洞，攻击者可以通过特制请求执行任意系统命令，可能导致服务器被完全控制，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5890.html
