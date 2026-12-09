---
title: IP-guard WebServer view.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: IP-guard WebServer
published: '2023-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LUilo38nBNFFtT-3tMI4m6hm4TGzG-sFTozETZdzTgd2eDggxQ5GNcFgjOH3WWPiSdf0rWHGN1d5l7yoJL4Ijf44cutBjKpE3voavI8XzQ
references:
- https://gobysec.net/updates#IP-guard
---

# IP-guard WebServer view.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LUilo38nBNFFtT-3tMI4m6hm4TGzG-sFTozETZdzTgd2eDggxQ5GNcFgjOH3WWPiSdf0rWHGN1d5l7yoJL4Ijf44cutBjKpE3voavI8XzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：IP-guard WebServer
- **收录日期**：2023-11-10
- **PoC 状态**：Not yet public

## 描述

IP-guard 是由溢信科技股份有限公司开发的一款终端安全管理软件，旨在帮助企业保护终端设备安全、数据安全、管理网络使用和简化IT系统管理。IP-Guard 版本小于4.81.0307.0 存在漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#IP-guard
