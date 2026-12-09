---
title: SuperMap iServer /login.json 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: SuperMap iServer
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oQoSMoNevzuFq8nq_-FYUrHO_dVzeCksZx-bEIAjchJ80FymAjIR8y0J35-io2rCeXlY3Ri8W3zgM2p91hlmhpdR3N6Jdjrt2CA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-14393
- https://avd.aliyun.com/detail?id=AVD-2025-1805628
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-1705920
- https://zone.ci/vulns/msec/307886.html
- https://blog.csdn.net/hope8/article/details/154110396
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-20203
---

# SuperMap iServer /login.json 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oQoSMoNevzuFq8nq_-FYUrHO_dVzeCksZx-bEIAjchJ80FymAjIR8y0J35-io2rCeXlY3Ri8W3zgM2p91hlmhpdR3N6Jdjrt2CA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：SuperMap iServer
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

SuperMap iServer 是基于跨平台 GIS 内核的云 GIS 应用服务器产品，该产品提供从客户端到服务器端的多层次扩展的面向服务 GIS 的开发框架。SuperMap iServer /login.json存在远程命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-14393
- https://avd.aliyun.com/detail?id=AVD-2025-1805628
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-1705920
- https://zone.ci/vulns/msec/307886.html
- https://blog.csdn.net/hope8/article/details/154110396
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-20203
