---
title: H3C 用户自助服务平台 /mselfservice/javax.faces.resource/dynamiccontent.properties.xhtml 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: H3C用户自助服务平台
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QGAvCIzoJcwmwjoWhHwgEwP-FSr-tgU6_3nnVuXzWNFqSC97iiIrsLmzwB_WTmwbsMBcAVhJK9UXg7wG7-AR7s0tDH2vOxQb5btlFjVrCf0hCHsGMM9bQ3c95M0uA55ZsmTCCicd2aNmJiudGOLq3FBNBSpqWzT_7yeYsXpWLWOZk0wbMu0pIo1rqa1j
references:
- https://gobysec.net/updates#H3C
---

# H3C 用户自助服务平台 /mselfservice/javax.faces.resource/dynamiccontent.properties.xhtml 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QGAvCIzoJcwmwjoWhHwgEwP-FSr-tgU6_3nnVuXzWNFqSC97iiIrsLmzwB_WTmwbsMBcAVhJK9UXg7wG7-AR7s0tDH2vOxQb5btlFjVrCf0hCHsGMM9bQ3c95M0uA55ZsmTCCicd2aNmJiudGOLq3FBNBSpqWzT_7yeYsXpWLWOZk0wbMu0pIo1rqa1j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：H3C用户自助服务平台
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

H3C用户自助服务平台是一种基于云计算和自动化技术的管理平台，旨在提供自助式、智能化的网络设备和服务管理解决方案。该平台通过集成多种功能和工具，帮助企业用户更高效地管理和维护其网络设备，并提供更好的用户体验。H3C用户自助服务平台dynamiccontent.properties.xhtml接口出存在命令执行漏洞，未经身份验证的攻击者可以利用此漏洞执行任意指令，写入后门文件，导致整个wb服务器存在被控的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#H3C
