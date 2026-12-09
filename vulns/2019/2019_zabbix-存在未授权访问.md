---
title: Zabbix 存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: zabbix
product: Zabbix
published: '2019-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U7p-X8TBqKd2wQUL0RZAHsCoHXODPFnjq1XZl4KaOWZjg8CCT3BcSB9py43eUfpn-taya8Dfmg
references:
- https://www.cnblogs.com/taoqinggang/articles/18026826
- https://www.ctfiot.com/27130.html
- https://blog.csdn.net/qq_41567985/article/details/133360201
- https://www.ddpoc.com/DVB-2022-3540.html
- https://cn-sec.com/archives/1233236.html
- https://www.cnblogs.com/qtzd/p/14971749.html
- https://www.163.com/dy/article/JIGPPBGU0511A5GF.html
- https://cloud.tencent.com/developer/article/2085260
- https://www.geekby.site/2022/03/zabbix%E6%BC%8F%E6%B4%9E%E6%B7%B1%E5%85%A5%E5%88%A9%E7%94%A8/
- https://github.com/hsltz/zabbix_gui_scanner
---

# Zabbix 存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U7p-X8TBqKd2wQUL0RZAHsCoHXODPFnjq1XZl4KaOWZjg8CCT3BcSB9py43eUfpn-taya8Dfmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Zabbix
- **收录日期**：2019-10-09
- **PoC 状态**：Not yet public

## 描述

Zabbix SIA Zabbix是拉脱维亚Zabbix SIA公司的一套开源的监控系统。Zabbix 4.4及之前版本中的zabbix.php?action=dashboard.view&dashboardid=1存在授权问题漏洞。该漏洞源于网络系统或产品中缺少身份验证措施或身份验证强度不足。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/taoqinggang/articles/18026826
- https://www.ctfiot.com/27130.html
- https://blog.csdn.net/qq_41567985/article/details/133360201
- https://www.ddpoc.com/DVB-2022-3540.html
- https://cn-sec.com/archives/1233236.html
- https://www.cnblogs.com/qtzd/p/14971749.html
- https://www.163.com/dy/article/JIGPPBGU0511A5GF.html
- https://cloud.tencent.com/developer/article/2085260
- https://www.geekby.site/2022/03/zabbix%E6%BC%8F%E6%B4%9E%E6%B7%B1%E5%85%A5%E5%88%A9%E7%94%A8/
- https://github.com/hsltz/zabbix_gui_scanner
