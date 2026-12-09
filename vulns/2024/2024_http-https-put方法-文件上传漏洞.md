---
title: HTTP/HTTPS PUT方法 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: HTTP HTTPS
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aDywPn_On2NWiEnvfzUQZvQJ5hwugF6GoqkIK8_yM7VE_rzcEu2A8pTlQGEJtt1bx-o0cnUg4aVEGEqVtcvaOw
references: []
---

# HTTP/HTTPS PUT方法 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aDywPn_On2NWiEnvfzUQZvQJ5hwugF6GoqkIK8_yM7VE_rzcEu2A8pTlQGEJtt1bx-o0cnUg4aVEGEqVtcvaOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：HTTP HTTPS
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

PUT方法是HTTP协议中的一种请求方法，通常用于向服务器上传文件或创建新资源，然而，如果服务器没有正确验证或眼制对PUT方法的访问权限，攻击者可以构造恶意的PUT请求，将恶意文件上传到服务器上，进而执行任意代码或者破坏目标系统的完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
