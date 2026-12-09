---
title: 金蝶 EAS appmonitor/protect/jndi/loadTree 路径 jndiName 参数远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 金蝶
product: 金蝶EAS
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jx7BXyhNLE_d_59iBDJQ1pP2Z6iBcX1HUnBDVD3J4vC826oSrsPMNTcytV1bYIV6rBSwzB4gIREWYv5s4raI8HeL3immoorMz0Q7NS6lEFzLie5f7Qgr5IUnkgSRwdXMKt_3pdfoj5c90zWH5OedI_POoYEY
references:
- https://gobysec.net/updates#Kingdee
---

# 金蝶 EAS appmonitor/protect/jndi/loadTree 路径 jndiName 参数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jx7BXyhNLE_d_59iBDJQ1pP2Z6iBcX1HUnBDVD3J4vC826oSrsPMNTcytV1bYIV6rBSwzB4gIREWYv5s4raI8HeL3immoorMz0Q7NS6lEFzLie5f7Qgr5IUnkgSRwdXMKt_3pdfoj5c90zWH5OedI_POoYEY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：金蝶EAS
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

金蝶 EAS Cloud 融合了金蝶苍穹的 gPaaS 功能，是基于云原生架构的平台产品，可以进行容器化部署，具备一切云原生的架构特性，是一款拥有最先进底层架构的平台产品。金蝶 EAS Cloud 存在 jndi 注入漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Kingdee
