---
title: Weblogic wls9-async反序列化远程命令执行漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: oracle
product: Weblogic
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i5beFuMF-0QK5Wkhr8LJfQBFDlibiZ-LbTW8uB4pIeV7xaHg41AGmHYEFMQBLvMkGOAOwDLq2_XUkdfOhebAZUjv4fHzk_KQZXbXV5e3tYcPnw
references:
- https://www.ddpoc.com/DVB-2021-2123.html
---

# Weblogic wls9-async反序列化远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i5beFuMF-0QK5Wkhr8LJfQBFDlibiZ-LbTW8uB4pIeV7xaHg41AGmHYEFMQBLvMkGOAOwDLq2_XUkdfOhebAZUjv4fHzk_KQZXbXV5e3tYcPnw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Weblogic
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

WebLogic wls9-async组件存在缺陷，通过WebLogicServer构建的网站存在安全隐患。攻击者可以构造HTTP请求获取目标服务器的权限，在未授权的情况下远程执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2123.html
