---
title: Ivanti MobileIron Sentry MICS管理门户RCE
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Sentry
published: '2023-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gj8sQhpYo89JNo_coZtKRnvncQTiFunA5GIRTFv9fwDmPZlq1riDtXVzuwd0SUbpanqdyFgOIP3Fg1xmnR3PitnQiSJN
references:
- https://www.ddpoc.com/DVB-2023-5419.html
---

# Ivanti MobileIron Sentry MICS管理门户RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gj8sQhpYo89JNo_coZtKRnvncQTiFunA5GIRTFv9fwDmPZlq1riDtXVzuwd0SUbpanqdyFgOIP3Fg1xmnR3PitnQiSJN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Sentry
- **收录日期**：2023-11-07
- **PoC 状态**：Not yet public

## 描述

由于 Apache HTTPD 配置限制不足,Ivanti MobileIron Sentry 版本 9.18.0 及更低版本中的 MICS管理门户中存在安全漏洞，该漏洞可绕过管理界面上的身份验证控制，执行任意命令，通过该漏洞可以获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5419.html
