---
title: 西部数据 NAS modUserName存在远程命令执行漏洞
cve: ''
severity: 严重
type: 命令注入,鉴权绕过
vendor: ''
product: Western Data NAS
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nwaA8LMN7us5q5jOVjcR9T1Km2jjZauX1z4lb6j_AzLyCud6GhiZbb-H7H1SmMYQ70zuBTy-dxKoUmNohSKaP06k81TvaZgYa5APRtF1rIJ6iNE12g
references:
- https://mrxn.net/jswz/west-nas-modUserName-rce.html
- https://cn-sec.com/archives/4741045.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://nosec.org/m/share/2664.html
- https://cloud.tencent.com/developer/article/2583010
---

# 西部数据 NAS modUserName存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nwaA8LMN7us5q5jOVjcR9T1Km2jjZauX1z4lb6j_AzLyCud6GhiZbb-H7H1SmMYQ70zuBTy-dxKoUmNohSKaP06k81TvaZgYa5APRtF1rIJ6iNE12g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入,鉴权绕过
- **影响产品**：Western Data NAS
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

Western Digital My CloudNAS是一款应用广泛的网络连接云存储设备，可用于托管文件，并自动备份和同步该文件与各种云和基于Web的服务。此外，该设备不仅可让用户共享家庭网络中的文件，而且私有云功能还允许用户随时随地访问该文件数据，西部数据NAS modUserName存在远程命令执行漏洞，未经授权的攻击者可通过该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/west-nas-modUserName-rce.html
- https://cn-sec.com/archives/4741045.html
- https://wiki.exploitee.rs/index.php/Western_Digital_MyCloud
- https://nosec.org/m/share/2664.html
- https://cloud.tencent.com/developer/article/2583010
