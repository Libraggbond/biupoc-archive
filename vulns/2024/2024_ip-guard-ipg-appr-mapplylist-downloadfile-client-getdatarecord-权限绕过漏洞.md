---
title: IP-guard /ipg/appr/MApplyList/downloadFile_client/getdatarecord 权限绕过漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: ''
product: IP-guard
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v3EO8E-rMnp-8TlVZb-TJW79dzz36wJsiPBWqYZEuokdhs0ReLWrpgI36eP1GZ9XRWort2DKwaq1nB1ombO4zQ0WKVECEEZDkz_m8VW4hBYZvAAeWW6W8JHfUygYRKhyoIY-FU1PO9H2r9k
references:
- https://gobysec.net/updates#IP-guard
---

# IP-guard /ipg/appr/MApplyList/downloadFile_client/getdatarecord 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v3EO8E-rMnp-8TlVZb-TJW79dzz36wJsiPBWqYZEuokdhs0ReLWrpgI36eP1GZ9XRWort2DKwaq1nB1ombO4zQ0WKVECEEZDkz_m8VW4hBYZvAAeWW6W8JHfUygYRKhyoIY-FU1PO9H2r9k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：IP-guard
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

IP-guard是由溢信科技股份有限公司开发的一款终端安全管理软件，旨在帮助企业保护终端设备安全、数据安全、管理网络使用和简化IT系统管理。攻击者可通过该漏洞绕过前台读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#IP-guard
