---
title: Apache HertzBeat /api/account/auth/form 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,AI
vendor: apache
product: Apache HertzBeat
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NH9JAjhmdf1ffawdjQsbNR57JvP9Zs4QGg9VDrjds1_XyB9xw7qjuQXgRnsecv1BYRiJKal1rsuu1L1FarVTTlALlSWlUlZxEUTiJ9UPtojmgRZ6Zg
references:
- https://cn-sec.com/archives/3476346.html
- https://www.exploit-db.com/exploits/52563
- https://s4e.io/tools/apache-hertzbeat-default-login-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/10638
- https://hertzbeat.apache.org/docs/start/account-modify/
---

# Apache HertzBeat /api/account/auth/form 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NH9JAjhmdf1ffawdjQsbNR57JvP9Zs4QGg9VDrjds1_XyB9xw7qjuQXgRnsecv1BYRiJKal1rsuu1L1FarVTTlALlSWlUlZxEUTiJ9UPtojmgRZ6Zg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,AI
- **影响产品**：Apache HertzBeat
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

Apache HertzBeat 是一款开源的实时监控告警工具，支持对操作系统、中间件、数据库等多种对象进行监控，并提供 Web 界面进行管理。Apache HertzBeat系统平台存在弱口令漏洞。攻击者可以通过使用默认的弱口令登录管理平台，进而获取系统的管理权限，可能导致敏感信息泄露、设备配置被篡改等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3476346.html
- https://www.exploit-db.com/exploits/52563
- https://s4e.io/tools/apache-hertzbeat-default-login-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/10638
- https://hertzbeat.apache.org/docs/start/account-modify/
