---
title: 用友 BIP ServiceDispatcher 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 文件上传,代码执行
vendor: 用友
product: 用友BIP ServiceDispatcher
published: '2024-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B2vHYLVm4Uvi4-zzNjuQV48Ec4oVylYPLiHqjQSy6UK8t9-vepM7SONEvwC6v8LZtHMdDGDOL1cjOQQSl2I-WMG662_Jtx5FSAt8rlhYFISXwl7B67A
references:
- https://gobysec.net/updates#Yonyou
---

# 用友 BIP ServiceDispatcher 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B2vHYLVm4Uvi4-zzNjuQV48Ec4oVylYPLiHqjQSy6UK8t9-vepM7SONEvwC6v8LZtHMdDGDOL1cjOQQSl2I-WMG662_Jtx5FSAt8rlhYFISXwl7B67A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,代码执行
- **影响产品**：用友BIP ServiceDispatcher
- **收录日期**：2024-01-30
- **PoC 状态**：Not yet public

## 描述

用友 YonBIP 是用友软件公司推出的一款企业智能化平台，旨在通过集成多种业务应用和服务，帮助企业实现数字化转型，提高运营效率和决策智能。用友 YonBIP 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
