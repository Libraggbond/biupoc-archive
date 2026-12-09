---
title: 致远A8协同管理系统 3.1 /logs/login.log-信息泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: 致远
product: 致远A8协同管理系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V1veBgqHrXDUEksC9_gHGQrKMHfVNLrhUYshIhVvm38nrUUAFCTlc3diC1mC9g7pE_EUP2bCur4qH4NcNafJxJF8CoVPrRho9gvlmb68xa_YNg
references:
- https://www.ddpoc.com/DVB-2021-1957.html
---

# 致远A8协同管理系统 3.1 /logs/login.log-信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V1veBgqHrXDUEksC9_gHGQrKMHfVNLrhUYshIhVvm38nrUUAFCTlc3diC1mC9g7pE_EUP2bCur4qH4NcNafJxJF8CoVPrRho9gvlmb68xa_YNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：致远A8协同管理系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】致远A8协同管理系统 【涉及版本】3.1 【漏洞描述】该系统日志文件存储在logs/login.log下，并且未作任何权限控制，测试发现大部分在用系统都存在logs目录遍历漏洞，因此导致致远A8协同管理系统用户登录信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1957.html
