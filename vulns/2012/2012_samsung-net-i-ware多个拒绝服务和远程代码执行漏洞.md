---
title: Samsung NET-i ware多个拒绝服务和远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Samsung NET-i ware
published: '2012-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sf0aRq3dFBthxX0BBYWmgfbJmWo3Nmt9hdQppUjJMXLxflag3Db6F5xObEGzeD9FHCmdmfRndgHF0-MBzrx13Re6S8Wtm-m_Vj8Jz0VTjtS71q8IP6aUUBAU
references:
- https://www.exploit-db.com/exploits/18765
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75070
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75066
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75069
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26123
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ACTIVEX:SAMSUNG-BACKUP.html
---

# Samsung NET-i ware多个拒绝服务和远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sf0aRq3dFBthxX0BBYWmgfbJmWo3Nmt9hdQppUjJMXLxflag3Db6F5xObEGzeD9FHCmdmfRndgHF0-MBzrx13Re6S8Wtm-m_Vj8Jz0VTjtS71q8IP6aUUBAU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Samsung NET-i ware
- **收录日期**：2012-08-15
- **PoC 状态**：Not yet public

## 描述

Samsung NET-I ware中存在多个拒绝服务和远程代码执行漏洞。攻击者可利用这些漏洞在使用ActiveX控件（典型如Internet Explorer）的应用程序上下文中执行任意代码，或导致拒绝服务。Samsung NET-i ware 1.37及之前版本中存在这些漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/18765
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75070
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75066
- https://exchange.xforce.ibmcloud.com/vulnerabilities/75069
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=26123
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ACTIVEX:SAMSUNG-BACKUP.html
