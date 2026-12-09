---
title: Metinfo_v5.3.10_logincheck_rfi-远程文件包含
cve: ''
severity: 中危
type: 远程文件包含
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SrZq7kA8Ri27JVq5WxemzFaLdFzOEiHJeG8D927noPjvl2ulv_yqhw-KcuhtXx-cu6ISonqhjHylh9FINovmNhslvNfQrsCwTdY
references:
- https://www.ddpoc.com/DVB-2021-409.html
---

# Metinfo_v5.3.10_logincheck_rfi-远程文件包含

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SrZq7kA8Ri27JVq5WxemzFaLdFzOEiHJeG8D927noPjvl2ulv_yqhw-KcuhtXx-cu6ISonqhjHylh9FINovmNhslvNfQrsCwTdY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程文件包含
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Metinfo 【涉及版本】5.3.10 【漏洞描述】Metinfo_v5.3.10的logincheck_rfi文件对包含文件过滤不严，导致存在远程文件包含漏洞，攻击者可以利用此漏洞包含恶意文件，配合文件上传达到控制服务器的效果

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-409.html
