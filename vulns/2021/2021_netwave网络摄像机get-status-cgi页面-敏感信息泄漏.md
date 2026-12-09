---
title: NETWAVE网络摄像机get_status.cgi页面-敏感信息泄漏
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: NETWAVE网络摄像机
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r73R3LIPb4dkbIUSeheHGw7fh9Nop1hKHrNRXNRqyIh5XNl5JSW2ln2bCrZ8zWDo0p45DDsorsJ2NeTPUt5Rg0ww76phWwlu-LN6qThIsqmppEJF3bFHDA
references:
- https://www.ddpoc.com/DVB-2021-427.html
---

# NETWAVE网络摄像机get_status.cgi页面-敏感信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r73R3LIPb4dkbIUSeheHGw7fh9Nop1hKHrNRXNRqyIh5XNl5JSW2ln2bCrZ8zWDo0p45DDsorsJ2NeTPUt5Rg0ww76phWwlu-LN6qThIsqmppEJF3bFHDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：NETWAVE网络摄像机
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】NETWAVE IP Camera 【漏洞描述】 NETWAVE IP Camera是由荷兰NetWaveSystemsB.V.公司生产的网络摄像头产品。NETWAVE IPCamera的页面get_status.cgi页面存在非授权访问信息泄露风险(如:获到设备的mac地址等)，攻击者可利用该页面泄露的信息为下一步行动提供便利。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-427.html
