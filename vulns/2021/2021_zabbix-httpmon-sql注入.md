---
title: Zabbix httpmon-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: zabbix
product: Zabbix
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yrWzlTk1ITGAIffo6AoBB7hpohkQUARAV4R0M01B38LPNDy0AVJM_IzqoBI-1cmj
references:
- https://www.ddpoc.com/DVB-2021-1816.html
---

# Zabbix httpmon-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yrWzlTk1ITGAIffo6AoBB7hpohkQUARAV4R0M01B38LPNDy0AVJM_IzqoBI-1cmj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Zabbix
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Zabbix网络监控系统 【涉及版本】Zabbix网络监控系统所有版本 【漏洞描述】该系统httpmon.php文件存在sql注入漏洞，被SQL注入后可能导致网页被篡改；数据被篡改；核心数据被窃取；数据库所在服务器被攻击变成傀儡主机等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1816.html
