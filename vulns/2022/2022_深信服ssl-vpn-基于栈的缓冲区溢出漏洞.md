---
title: 深信服SSL VPN 基于栈的缓冲区溢出漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: 深信服
product: ssl
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3LFwVNhG44_LLNVYyhRRnPsu05_tGKgQLwOBUnlZy5hU4engwMZ5a4sRlaxQ22-PpaBcjzT1XcjD8ErN06rM5tt7ZaiW1acA2qbEJ1E
references:
- https://stack.chaitin.com/vuldb/detail/3b4a312b-5893-458c-8cd8-4bb67687a3e4
---

# 深信服SSL VPN 基于栈的缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3LFwVNhG44_LLNVYyhRRnPsu05_tGKgQLwOBUnlZy5hU4engwMZ5a4sRlaxQ22-PpaBcjzT1XcjD8ErN06rM5tt7ZaiW1acA2qbEJ1E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：ssl
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

SANGFOR SSL VPN是中国深信服（SANGFOR）公司的一套以SSL/IPSec二合一VPN安全网关为基础，融合多种移动终端的安全接入方式的统一业务安全接入平台。 深信服SSL VPN M6.3R1及之前的版本的客户端中的SangforCSClient 5.9.0.1版本存在基于栈的缓冲区溢出漏洞。远程攻击者可借助特制的html文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3b4a312b-5893-458c-8cd8-4bb67687a3e4
