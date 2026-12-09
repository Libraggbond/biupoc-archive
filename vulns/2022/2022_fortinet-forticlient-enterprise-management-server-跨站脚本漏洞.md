---
title: Fortinet FortiClient Enterprise Management Server 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: fortinet
product: Fortinet FortiClient Enterprise Management Server
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xYYRJb7ueko_nupdacZXnN7FHFHeuHRAXYhGrORsl2B1GCxR31cwBcxUf3VTHRpNGKHTOD5QcUWIWqQyKulJTk4hES3meTxFTigO87Ta077KHBu0Tf213BA
references:
- https://scanrepeat.com/vulnerability-database/forticlient-enterprise-management-server-cross-site-scripting
- https://fortiguard.fortinet.com/psirt/FG-IR-26-099
- https://www.ithome.com.tw/news/174790
- https://www.tenable.com/plugins/nessus/234214
- https://fortiguard.fortinet.com/psirt/FG-IR-23-344
- https://www.cvedetails.com/version/1884832/Fortinet-Forticlient-Enterprise-Management-Server-7.4.0.html
- https://app.opencve.io/cve/?product=forticlient_endpoint_management_server&vendor=fortinet
---

# Fortinet FortiClient Enterprise Management Server 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xYYRJb7ueko_nupdacZXnN7FHFHeuHRAXYhGrORsl2B1GCxR31cwBcxUf3VTHRpNGKHTOD5QcUWIWqQyKulJTk4hES3meTxFTigO87Ta077KHBu0Tf213BA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Fortinet FortiClient Enterprise Management Server
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiClient Enterprise Management Server（EMS）是美国飞塔（Fortinet）公司的一款FortiClient企业管理器。该产品主要用于对多个FortiClient进行可扩展和集中式管理。 Fortinet FortiClient EMS 6.2.0及之前版本中存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://scanrepeat.com/vulnerability-database/forticlient-enterprise-management-server-cross-site-scripting
- https://fortiguard.fortinet.com/psirt/FG-IR-26-099
- https://www.ithome.com.tw/news/174790
- https://www.tenable.com/plugins/nessus/234214
- https://fortiguard.fortinet.com/psirt/FG-IR-23-344
- https://www.cvedetails.com/version/1884832/Fortinet-Forticlient-Enterprise-Management-Server-7.4.0.html
- https://app.opencve.io/cve/?product=forticlient_endpoint_management_server&vendor=fortinet
