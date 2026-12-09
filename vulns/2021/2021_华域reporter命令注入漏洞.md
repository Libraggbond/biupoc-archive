---
title: 华域Reporter命令注入漏洞
cve: ''
severity: 严重
type: 命令注入
vendor: ''
product: 华域reporter
published: '2021-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Eua0Fs2YTzY2PcIVkm5AQRanuCP3ZzATyjTLOgzaxakIT0r97k-eLhWAqixMOCpR0wbV4UjbkgCS4tU
references:
- https://www.ddpoc.com/DVB-2021-3013.html
---

# 华域Reporter命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eua0Fs2YTzY2PcIVkm5AQRanuCP3ZzATyjTLOgzaxakIT0r97k-eLhWAqixMOCpR0wbV4UjbkgCS4tU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：华域reporter
- **收录日期**：2021-11-15
- **PoC 状态**：Not yet public

## 描述

该组件的设备较多，多用于上网行为管理设备的报表系统，该漏洞利用难度低，影响范围较广，无需登录可直接以root权限执行任意命令，从而控制该设备，进而控制内网其它服务器和终端设备，该设备一旦被控制，可能会影响到整个内网。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3013.html
