---
title: Cockpit requestreset远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Cockpit
published: '2021-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kzrkOXSr_BDX1CSY22N5LpzWbm_3zsScbOG95n7XOKHZfOhPQsg-PspXF8XoLrYovneQv9bKmq-Cvco2IzG0_uvonL8BQME
references:
- https://www.ddpoc.com/DVB-2021-2614.html
---

# Cockpit requestreset远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kzrkOXSr_BDX1CSY22N5LpzWbm_3zsScbOG95n7XOKHZfOhPQsg-PspXF8XoLrYovneQv9bKmq-Cvco2IzG0_uvonL8BQME) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Cockpit
- **收录日期**：2021-07-26
- **PoC 状态**：Not yet public

## 描述

Cockpit CMS是Agentejo开发的内容管理平台，该CMS<0.6.1版本密码重置处存在远程命令执行漏洞，攻击者可以利用该漏洞执行任意命令，进而控制服务器

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2614.html
