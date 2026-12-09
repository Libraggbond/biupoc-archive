---
title: FH Admin Shiro反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: apache
product: FH Admin Shiro
published: '2021-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_6pyyrfyXZOHkGJ2iaOIFaycSI9irK7BVRTcCWFfCf2F702BRQntK9oaf8A64UAzBVt3j8-yMXEV
references:
- https://www.ddpoc.com/DVB-2021-2616.html
---

# FH Admin Shiro反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_6pyyrfyXZOHkGJ2iaOIFaycSI9irK7BVRTcCWFfCf2F702BRQntK9oaf8A64UAzBVt3j8-yMXEV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：FH Admin Shiro
- **收录日期**：2021-07-26
- **PoC 状态**：Not yet public

## 描述

FH Admin是一款java快速开发平台，适用于快速搭建平台，该平台存在Shiro反序列化漏洞，该平台使用的为默认密钥，攻击者可通过该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2616.html
