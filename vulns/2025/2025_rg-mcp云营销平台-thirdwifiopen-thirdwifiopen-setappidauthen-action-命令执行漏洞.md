---
title: RG-MCP云营销平台 /thirdWifiOpen/thirdWifiOpen!setAppIdAuthen.action 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,HW-2023
vendor: ''
product: RG-MCP云营销
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ukZ30GARuVY556myUbqsvHul_bUeRgfBPEtEXbs-GUwUHLXLSQrxDzRR_KlUygnooPChT5UDawmNFXdfFUSG15IxJ1TXhA_QBH9uT_H-pwlJSz95lUYwHrH5u9y5eq6wBSxhhee9xF3ATQ
references:
- https://www.ddpoc.com/DVB-2024-7761.html
- https://nosec.org/m/share/5893.html
- https://cn-sec.com/archives/4294684.html
- https://www.ddpoc.com/DVB-2024-7762.html
---

# RG-MCP云营销平台 /thirdWifiOpen/thirdWifiOpen!setAppIdAuthen.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ukZ30GARuVY556myUbqsvHul_bUeRgfBPEtEXbs-GUwUHLXLSQrxDzRR_KlUygnooPChT5UDawmNFXdfFUSG15IxJ1TXhA_QBH9uT_H-pwlJSz95lUYwHrH5u9y5eq6wBSxhhee9xF3ATQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,HW-2023
- **影响产品**：RG-MCP云营销
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

RG-MCP云营销平台是锐捷网络针对诸如商贸连 锁、酒店、购物中心、无线城市、交通场站、旅游景点和金融网点等有广告营销需求和市场前景的 商业场所开发的一款广告推送平台系统。RG-MCP云营销平台 /thirdWifiOpen/thirdWifiOpen!setAppIdAuthen.action 存在命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7761.html
- https://nosec.org/m/share/5893.html
- https://cn-sec.com/archives/4294684.html
- https://www.ddpoc.com/DVB-2024-7762.html
