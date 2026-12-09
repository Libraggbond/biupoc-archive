---
title: Wifi-soft UniBox Controller /authentication/test_userlogin.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Wifi-soft UniBox
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rC_fuw-uXCtmfLoHgEsYqpwdWFBw3_DL7s6bnwSi9BMUWw6cm6uP80tbNX0DHlVutNA0RnY-ZVmL1wF760GmQqTxI_zXBbFcqqTPQWIeTdYvoJJSahSQPc9CNy-_JkM2rHnTkw_UtSqgsf1B
references:
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://ddpoc.com/DVB-2025-9135.html
- https://cn.t00ls.com/articles-73321.html
- https://stack.chaitin.com/vuldb/detail/b3298a1c-b5f5-4672-adaa-4d8dc7c8ddca
- https://mrxn.net/record/202505
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# Wifi-soft UniBox Controller /authentication/test_userlogin.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rC_fuw-uXCtmfLoHgEsYqpwdWFBw3_DL7s6bnwSi9BMUWw6cm6uP80tbNX0DHlVutNA0RnY-ZVmL1wF760GmQqTxI_zXBbFcqqTPQWIeTdYvoJJSahSQPc9CNy-_JkM2rHnTkw_UtSqgsf1B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Wifi-soft UniBox
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

Wifi-soft UniBox controller 是一款好用的路由器产品。&nbsp;Wifi-soft UniBox controller 的/authentication/test_userlogin.php 受命令注入漏洞的影响，未授权的攻击者可通过该漏洞在服务器端任意执行代码，获取服务器权限进而控制整个路由器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://ddpoc.com/DVB-2025-9135.html
- https://cn.t00ls.com/articles-73321.html
- https://stack.chaitin.com/vuldb/detail/b3298a1c-b5f5-4672-adaa-4d8dc7c8ddca
- https://mrxn.net/record/202505
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
