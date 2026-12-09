---
title: ASUS RT-AX56U 敏感信息泄漏漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: ASUS RT-AX56U
published: '2023-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LcSo_dCio0q2c_4_hcsK2mBBYAXVw6ETaRVBwZmA1jJqYfZu-8kse_zzzuXAmkMo4F5y1_NKFBDkjT02rA
references:
- https://gobysec.net/updates#ASUS
---

# ASUS RT-AX56U 敏感信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LcSo_dCio0q2c_4_hcsK2mBBYAXVw6ETaRVBwZmA1jJqYfZu-8kse_zzzuXAmkMo4F5y1_NKFBDkjT02rA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：ASUS RT-AX56U
- **收录日期**：2023-06-01
- **PoC 状态**：Not yet public

## 描述

ASUS RT-AX56U为WiFi6双频1800M电竞路由，支持 WiFi6 (802.11ax) 标准和 80MHz 带宽提供更好的网络性能与效率。并搭载了Trend Micro™ 支持的 AiProtection 商业级安全防护功能，为所有连网的智能设备提供网络安全防护。构造请求发送到存在漏洞的设备之后，可以读取系统中的passwd或shadow文件造成管理员用户的密码信息泄漏问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#ASUS
