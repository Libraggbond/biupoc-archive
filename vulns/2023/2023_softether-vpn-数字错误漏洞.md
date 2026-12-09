---
title: SoftEther VPN 数字错误漏洞
cve: ''
severity: 高危
type: 整数溢出
vendor: softether
product: SoftEther VPN
published: '2023-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5PdPk8aw4MOB0AAxP1C-KVg02LAcktbKwqqR8xM-fMhNTQYmpYsHZHtjl63Wql0Kwas06oz98aJg9BE
references:
- https://stack.chaitin.com/vuldb/detail/82e72d92-f015-42a9-a0fe-7584d802c918
---

# SoftEther VPN 数字错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5PdPk8aw4MOB0AAxP1C-KVg02LAcktbKwqqR8xM-fMhNTQYmpYsHZHtjl63Wql0Kwas06oz98aJg9BE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：整数溢出
- **影响产品**：SoftEther VPN
- **收录日期**：2023-10-13
- **PoC 状态**：Not yet public

## 描述

SoftEther VPN是一款开源的跨平台多协议VPN（虚拟专用网络）应用程序。 SoftEther VPN 5.01.9674 和 5.02 版本存在数字错误漏洞，该漏洞源于vpnserver OvsProcessData 函数中存在整数下溢漏洞，攻击者利用该漏洞可以发送特制的网络数据包导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/82e72d92-f015-42a9-a0fe-7584d802c918
