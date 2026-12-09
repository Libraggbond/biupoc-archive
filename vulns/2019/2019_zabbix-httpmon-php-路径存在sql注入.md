---
title: Zabbix /httpmon.php 路径存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: zabbix
product: Zabbix
published: '2019-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jJSFvA5DWhkK0t-J8mzRNbGHVsuT74scIPyQtkdhFD0WyXyab-yUzw9hbCa9TwUoYC5LA827tXKXlIXdx8UQFFtoXzY
references:
- https://qkl.seebug.org/vuldb/ssvid-62492
- https://zone.ci/aliyun/ali_nonvd/252325.html
- https://www.corelan.be/index.php/2013/10/04/zabbix-sql-injectionrce-cve-2013-5743/
- https://www.exploit-db.com/exploits/28972
- https://developer.aliyun.com/article/449580
- https://www.secpulse.com/archives/51168.html
- https://sn0x.medium.com/cve-2024-42327-exploiting-a-critical-zabbix-sql-injection-in-production-9c8bc7143e32
- https://www.exploit-db.com/exploits/52230
---

# Zabbix /httpmon.php 路径存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jJSFvA5DWhkK0t-J8mzRNbGHVsuT74scIPyQtkdhFD0WyXyab-yUzw9hbCa9TwUoYC5LA827tXKXlIXdx8UQFFtoXzY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Zabbix
- **收录日期**：2019-12-12
- **PoC 状态**：Not yet public

## 描述

Zabbix SIA Zabbix是拉脱维亚Zabbix SIA公司的一套开源的监控系统。Zabbix SIA Zabbix中存在SQL注入漏洞。该漏洞源于基于数据库的应用缺少对外部输入SQL语句的验证。攻击者可利用该漏洞执行非法SQL命令。以下产品及版本受到影响：Zabbix SIA Zabbix 1.8.18rc1之前的1.8.x版本，2.0.9rc1之前的2.0.x版本，2.1.7之前的2.1.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-62492
- https://zone.ci/aliyun/ali_nonvd/252325.html
- https://www.corelan.be/index.php/2013/10/04/zabbix-sql-injectionrce-cve-2013-5743/
- https://www.exploit-db.com/exploits/28972
- https://developer.aliyun.com/article/449580
- https://www.secpulse.com/archives/51168.html
- https://sn0x.medium.com/cve-2024-42327-exploiting-a-critical-zabbix-sql-injection-in-production-9c8bc7143e32
- https://www.exploit-db.com/exploits/52230
