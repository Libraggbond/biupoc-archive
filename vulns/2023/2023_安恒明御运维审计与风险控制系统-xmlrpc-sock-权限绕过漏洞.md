---
title: 安恒明御运维审计与风险控制系统 xmlrpc.sock 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: 安恒
product: 安恒明御运维审计与风险控制系统
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BYNBSecldIIeLJNCXEB82edl1M5VOZ5ryGe5VmAM6tgH4o_IuxAzGFlY6nYXxLnAn1L-EkF6rDDoIgwAWi4J7wvrdjCi3TPsbKOrlWTeIQnxA03iYmdu2samCUFvnZd6yWCBn-devw
references:
- https://gobysec.net/updates#Anhengming
---

# 安恒明御运维审计与风险控制系统 xmlrpc.sock 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BYNBSecldIIeLJNCXEB82edl1M5VOZ5ryGe5VmAM6tgH4o_IuxAzGFlY6nYXxLnAn1L-EkF6rDDoIgwAWi4J7wvrdjCi3TPsbKOrlWTeIQnxA03iYmdu2samCUFvnZd6yWCBn-devw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **影响产品**：安恒明御运维审计与风险控制系统
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

安恒的明御运维审计与风险控制系统是一款旨在提供安全运维管理和运维活动审计的解决方案。通过该系统，组织能够实现对关键资产的访问和操作的全面控制和审计，保障资产安全，并满足合规要求。攻击者可以通过明御运维审计与风险控制系统 xmlrpc.sock 接口 SSRF 漏洞，可以添加任意用户控制整个平台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Anhengming
