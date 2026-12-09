---
title: struts2_devmode-远程命令执行(CNVD-2016-04656)
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: struts2 devmode
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4v-fEdhRf4txOPnON0E9EGki-C6UTj1S1in7NSDJtusNnfCImE0IsPjrKEAzpgyswEbhGIpzCgH8NDqOLjG2AeMqPMh1IXquR1vRF1Sl
references:
- https://www.ddpoc.com/DVB-2021-1517.html
---

# struts2_devmode-远程命令执行(CNVD-2016-04656)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4v-fEdhRf4txOPnON0E9EGki-C6UTj1S1in7NSDJtusNnfCImE0IsPjrKEAzpgyswEbhGIpzCgH8NDqOLjG2AeMqPMh1IXquR1vRF1Sl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：struts2 devmode
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】struts2 【涉及版本】Struts 2.1.0 - Struts 2.3.1 【漏洞描述】 由于开启了 devMode 模式且 ApacheStruts 2官方以往修复措施未完善（溯及 S2-008漏洞），远程攻击者利用该漏洞可在服务器上执行任意命令，写入后门，从而入侵服务器，获取服务器的管理员权限，危害巨大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1517.html
