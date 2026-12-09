---
title: 宏景HCM /OfficeServer.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,两高一弱
vendor: 宏景
product: 宏景HCM
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gIPoxZEel9aX-P6oVg5uIQK6BmieHOVAlD2elks8gRRBu1YhwINkyD9594njpZaEy6KabFYorXOF5k_NX6DHjA6LrDil3mn4Pw
references:
- https://gobysec.net/updates#HJSOFT-HCM
---

# 宏景HCM /OfficeServer.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gIPoxZEel9aX-P6oVg5uIQK6BmieHOVAlD2elks8gRRBu1YhwINkyD9594njpZaEy6KabFYorXOF5k_NX6DHjA6LrDil3mn4Pw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,两高一弱
- **影响产品**：宏景HCM
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

北京宏景世纪软件股份有限公司（简称“宏景软件”）专注于国有企事业单位人力与人才管理数智化（数字化、智能化）产品的研发和应用推广。宏景HCM OfficeServer.jsp接口处存在任意文件上传漏洞，未经过身份认证的远程攻击者可利用此漏洞上传任意文件，最终可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#HJSOFT-HCM
