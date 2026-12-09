---
title: Sun RPC XDR库xdr_array()函数整数溢出漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Sun RPC
published: '2002-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WWsENz_Bwk4FzqJL8B-9rdj9pQhEv9t71_Tm4U5OqhaZJaDBtC4t_cEDSA9zwFZ3wY1HRZw0I7beqSNjlKwhpZefWM8bhk53Gpg
references:
- https://stack.chaitin.com/vuldb/detail/7a03e29a-5a25-4f19-8c40-b7e52ed5ebb6
---

# Sun RPC XDR库xdr_array()函数整数溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WWsENz_Bwk4FzqJL8B-9rdj9pQhEv9t71_Tm4U5OqhaZJaDBtC4t_cEDSA9zwFZ3wY1HRZw0I7beqSNjlKwhpZefWM8bhk53Gpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Sun RPC
- **收录日期**：2002-08-12
- **PoC 状态**：Not yet public

## 描述

Sun公司的XDR库中所带的xdr_array()函数中存在一个整数溢出漏洞，攻击者可能利用这个漏洞远程或本地获取root权限。由于很多厂商都使用了Sun的XDR库或者基于Sun的库进行开发，其中也包含了这些问题代码，因此很多厂商的应用程序也受此问题影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7a03e29a-5a25-4f19-8c40-b7e52ed5ebb6
