---
title: 网神-SecGate-3600-防火墙 app_av 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: SecGate
published: '2024-10-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_01z_8sGLqAXh4EFA5FwmTmSx24lYv5yTbHrJ9btA08dgqL7KJMha9PpqKc-nmwlNW8VMjuRittqdYgJe2RCN2TVxEeBl_OvBY4pq_LImcBQjo2Zw3MSMQ
references: []
---

# 网神-SecGate-3600-防火墙 app_av 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_01z_8sGLqAXh4EFA5FwmTmSx24lYv5yTbHrJ9btA08dgqL7KJMha9PpqKc-nmwlNW8VMjuRittqdYgJe2RCN2TVxEeBl_OvBY4pq_LImcBQjo2Zw3MSMQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：SecGate
- **收录日期**：2024-10-22
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
