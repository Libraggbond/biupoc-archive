---
title: SoftEther VPN 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: softether
product: SoftEther VPN
published: '2023-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N50ngl2R8P2v18xakuE8XpN_iJiaKLizRhX0hja3AVIoSxvwORSPP5kbNX789uYgzreh3n65v3lIL4btxJc8N-4
references:
- https://stack.chaitin.com/vuldb/detail/a383cdd8-5a87-4642-a73d-dac51f3c26c0
---

# SoftEther VPN 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N50ngl2R8P2v18xakuE8XpN_iJiaKLizRhX0hja3AVIoSxvwORSPP5kbNX789uYgzreh3n65v3lIL4btxJc8N-4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：SoftEther VPN
- **收录日期**：2023-10-13
- **PoC 状态**：Not yet public

## 描述

SoftEther VPN是一款开源的跨平台多协议VPN（虚拟专用网络）应用程序。 SoftEther VPN 5.02版本存在资源管理错误漏洞，该漏洞源于vpnserver ConnectionAccept() 函数中存在拒绝服务漏洞，攻击者利用该漏洞可以发送特制的网络数据包导致拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a383cdd8-5a87-4642-a73d-dac51f3c26c0
