---
title: Zabbix jsrpc.php profileIdx2参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: zabbix
product: Zabbix
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iGEJUQ9j1RLOsWj182zb55xr6tlp5g7JzK8gt3iPpeL6H__81kPC88_3G5esJMXHJXqGZ2sKevsT5qdVsEFLosIXxOtJ
references:
- https://www.ddpoc.com/DVB-2021-771.html
---

# Zabbix jsrpc.php profileIdx2参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iGEJUQ9j1RLOsWj182zb55xr6tlp5g7JzK8gt3iPpeL6H__81kPC88_3G5esJMXHJXqGZ2sKevsT5qdVsEFLosIXxOtJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Zabbix
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Zabbix 【漏洞描述】Zabbix网络监控系统，在开启guest用户的情况下，不用任何权限就可以通过httpmon进行SQL注入，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-771.html
