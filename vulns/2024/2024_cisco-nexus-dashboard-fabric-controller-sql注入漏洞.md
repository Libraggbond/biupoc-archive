---
title: Cisco Nexus Dashboard Fabric Controller SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: cisco
product: Cisco Nexus Dashboard Fabric Controller
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aKVPMsoHmpxptnBIFn99vTHvaD2X50SzOxquTkdKM90ehnabj4xAIHYYULbBejEvFh7nGVVJbPEGlIx28BVBkYTAspsgrUB2dGqvtvE6O0g
references: []
---

# Cisco Nexus Dashboard Fabric Controller SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aKVPMsoHmpxptnBIFn99vTHvaD2X50SzOxquTkdKM90ehnabj4xAIHYYULbBejEvFh7nGVVJbPEGlIx28BVBkYTAspsgrUB2dGqvtvE6O0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cisco Nexus Dashboard Fabric Controller
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Nexus Dashboard Fabric Controller是美国思科（Cisco）公司的一种用于管理 Cisco NX-OS 部署的综合网络管理平台，适用于数据中心的 LAN、SAN 和 IP Fabric for Media (IPFM) 网络 。 Cisco Nexus Dashboard Fabric Controller存在SQL注入漏洞，该漏洞源于对用户提供的输入验证不足。经过身份验证的具有只读权限的远程攻击者在受影响的设备上执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
