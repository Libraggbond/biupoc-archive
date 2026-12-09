---
title: Node-RED未授权任意命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Node-RED
published: '2022-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QYr3AdJdWq6o_ENGqYeQNwUW321i5Qrnaz7yM60Qp28nW3hmZ0x-WLBanqF9aH_reiyToKVOzY67Tga-PnQ
references:
- https://www.ddpoc.com/DVB-2022-3205.html
---

# Node-RED未授权任意命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QYr3AdJdWq6o_ENGqYeQNwUW321i5Qrnaz7yM60Qp28nW3hmZ0x-WLBanqF9aH_reiyToKVOzY67Tga-PnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Node-RED
- **收录日期**：2022-01-05
- **PoC 状态**：Not yet public

## 描述

Node-RED是构建物联网（IOT，Internet of Things）应用程序的一个工具，其重点是简化代码块的“连接”以执行任务。Node-RED存在未授权远程命令执行漏洞。由于Node-RED应用程序未强制执行任何类型的身份验证，因此可以未授权公开访问，攻击者通过组合特定的Flows以在目标系统上执行任意命令。此外，未授权滥用其他Node还可实现SSRF、本地文件包含、信息泄漏等攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3205.html
