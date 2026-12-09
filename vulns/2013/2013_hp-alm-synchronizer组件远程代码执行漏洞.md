---
title: HP ALM Synchronizer组件远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: HP ALM Synchronizer
published: '2013-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i3Hr38w8sydnFN1Fg0KUwIHJMccldQRPWYA9TdZ5MepqN2fjO5ImLvavtc_aNWRk899zxAN7MQfIBoPkeJ3HFErqaeIL6moRau_o9A
references:
- https://stack.chaitin.com/vuldb/detail/dcea1a90-6dfe-489d-a2d9-07a27dbb4342
---

# HP ALM Synchronizer组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i3Hr38w8sydnFN1Fg0KUwIHJMccldQRPWYA9TdZ5MepqN2fjO5ImLvavtc_aNWRk899zxAN7MQfIBoPkeJ3HFErqaeIL6moRau_o9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：HP ALM Synchronizer
- **收录日期**：2013-11-05
- **PoC 状态**：Not yet public

## 描述

HP Application Lifecycle Management（ALM）是美国惠普（HP）公司的一套应用生命周期管理解决方案。该方案提供了缺陷管理、需求管理、版本管理、项目质量进度报告等功能，可快速交付安全可靠的应用。 HP ALM中的Synchronizer组件1.4.2之前的版本中的GossipService SOAP Request功能中存在安全漏洞。远程攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/dcea1a90-6dfe-489d-a2d9-07a27dbb4342
