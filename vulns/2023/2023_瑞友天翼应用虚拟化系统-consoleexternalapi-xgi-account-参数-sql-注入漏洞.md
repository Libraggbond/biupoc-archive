---
title: 瑞友天翼应用虚拟化系统 ConsoleExternalApi.XGI account 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2023-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rM2u3PZceErpbdcjX9ycYw1o9-rdFn3xe4OEOxhqZXvnIiBHSyYTfrBBZX4b7EK_Iepods2YBOiFiE4OmbLFNOuRLX-wqGS1uZ5zSfLsPj683SkOUuN_pNpBJZvan-gZ8Q9iKQAT3dBPAEp96BbDPX7K7g
references:
- https://gobysec.net/updates#Realor
---

# 瑞友天翼应用虚拟化系统 ConsoleExternalApi.XGI account 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rM2u3PZceErpbdcjX9ycYw1o9-rdFn3xe4OEOxhqZXvnIiBHSyYTfrBBZX4b7EK_Iepods2YBOiFiE4OmbLFNOuRLX-wqGS1uZ5zSfLsPj683SkOUuN_pNpBJZvan-gZ8Q9iKQAT3dBPAEp96BbDPX7K7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2023-05-12
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统是基于服务器计算架构的应用虚拟化平台，它将用户各种应用软件集中部署到瑞友天翼服务集群，客户端通过WEB即可访问经服务器上授权的应用软件，实现集中应用、远程接入、协同办公等。攻击者可通过该sql注入漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Realor
