---
title: Corget GpsDget / 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: ''
published: '2026-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RQWpkNzZF64AxJsoRTEl82a8oXN6GNEkWL_iXjhEDdRqgyl8kEtogNOdj2DfrizxhIgvMZgQX9WNjg
references:
- https://gobysec.net/updates#
---

# Corget GpsDget / 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RQWpkNzZF64AxJsoRTEl82a8oXN6GNEkWL_iXjhEDdRqgyl8kEtogNOdj2DfrizxhIgvMZgQX9WNjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **收录日期**：2026-08-31
- **PoC 状态**：Not yet public

## 描述

Corget GpsDget 是 Corget 推出的 GPS 定位服务设备（GpsDget 2_3.2，build 2020-09-01，Gps2.0 产品线），内置 PTTServer HTTP 服务，用于车载、资产定位数据的采集、存储与下发，广泛应用于物流、车队管理与资产追踪等场景。Corget GpsDget 的 SendEmail 命令处理接口存在命令注入漏洞，攻击者可远程以 root 权限执行任意操作系统命令，读取或篡改定位服务数据并进一步攻击相邻网络。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
