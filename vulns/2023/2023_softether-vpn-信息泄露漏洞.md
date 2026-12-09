---
title: SoftEther VPN 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: softether
product: SoftEther VPN
published: '2023-10-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PjG0NVRFkQcReGTMdK0uVYF_2bUleNU-dYiI4UMUk9WPTfyUXHfzicUxaQU21ckI3cjBikP7DvlfgD8
references:
- https://stack.chaitin.com/vuldb/detail/98b872ad-0e44-4964-abc6-e19d65052fee
---

# SoftEther VPN 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PjG0NVRFkQcReGTMdK0uVYF_2bUleNU-dYiI4UMUk9WPTfyUXHfzicUxaQU21ckI3cjBikP7DvlfgD8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：SoftEther VPN
- **收录日期**：2023-10-13
- **PoC 状态**：Not yet public

## 描述

SoftEther VPN是一款开源的跨平台多协议VPN（虚拟专用网络）应用程序。 SoftEther VPN 4.41-9782-beta 和 5.01.9674版本存在信息泄露漏洞，该漏洞源于CtEnumCa()函数中存在信息泄露漏洞，攻击者利用该漏洞可以发送特制的网络数据包导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/98b872ad-0e44-4964-abc6-e19d65052fee
