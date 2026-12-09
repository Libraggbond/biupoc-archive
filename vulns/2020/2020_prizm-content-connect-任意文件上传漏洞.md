---
title: Prizm Content Connect 任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Prizm Content Connect
published: '2020-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3RihFi3bU73xVAxlg4YHfMWzVevQu2wc1vBNmVgwFR04VNUjFKuhmy3pyVFFAxTO_EK4cF7FTdtMLAYDviP7Hp1S9dgJlA
references:
- https://www.exploit-db.com/exploits/38204
- https://cxsecurity.com/issue/WLB-2013010091
- https://www.tenable.com/cve/CVE-2012-5190
- https://devhub.checkmarx.com/cve-details/cve-2012-5190/
- https://access.redhat.com/security/cve/cve-2012-5190
- https://www.securityfocus.com/bid/57242/info
---

# Prizm Content Connect 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3RihFi3bU73xVAxlg4YHfMWzVevQu2wc1vBNmVgwFR04VNUjFKuhmy3pyVFFAxTO_EK4cF7FTdtMLAYDviP7Hp1S9dgJlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Prizm Content Connect
- **收录日期**：2020-01-22
- **PoC 状态**：Not yet public

## 描述

Prizm Content Connect中存在任意文件上传漏洞，该漏洞源于上传之前程序没有充分验证文件。攻击者利用该漏洞在受影响计算机中上传任意文件，导致在受影响应用程序上下文中执行任意代码。Prizm Content Connect 5.1版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/38204
- https://cxsecurity.com/issue/WLB-2013010091
- https://www.tenable.com/cve/CVE-2012-5190
- https://devhub.checkmarx.com/cve-details/cve-2012-5190/
- https://access.redhat.com/security/cve/cve-2012-5190
- https://www.securityfocus.com/bid/57242/info
