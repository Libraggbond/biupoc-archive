---
title: 方德桌面操作系统nfs-drivermanager-server接口installDriver本地提权漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: 方德桌面操作系统
published: '2024-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3iHlEjkGOPgcI46vKeIoR1h-aP2FgLSrk6f51ndqSBIPBspWwIFtCNEOkpTCtMINIak7dNVNeVzWeO_0XXwQ1WGMOu3o8yTA_7ZWnYY80spK6ahq3Lcx67NC3bPrMEvHClnnxo1bK9kZUt1KZwA
references:
- https://www.ddpoc.com/DVB-2024-6664.html
---

# 方德桌面操作系统nfs-drivermanager-server接口installDriver本地提权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3iHlEjkGOPgcI46vKeIoR1h-aP2FgLSrk6f51ndqSBIPBspWwIFtCNEOkpTCtMINIak7dNVNeVzWeO_0XXwQ1WGMOu3o8yTA_7ZWnYY80spK6ahq3Lcx67NC3bPrMEvHClnnxo1bK9kZUt1KZwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：方德桌面操作系统
- **收录日期**：2024-04-08
- **PoC 状态**：Not yet public

## 描述

方德桌面操作系统nfs-drivermanager-server进程是root权限，其接口installDriver在普通用户权限下可以安装用户指定的驱动程序，导致本地提权漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6664.html
