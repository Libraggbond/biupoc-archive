---
title: Schneider Electric APC NMC /Forms/login1 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: schneider-electric
product: Schneider Electric APC NMC
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0KNaFmh2dRrOe9o1zuyBEnHRJmS_ruEVfCCZMHykTOheo65GZIyYxrRO52Egt3VwEAsqZ-ktq4Gq5apH0Jl2MmfnhLhT8axpBCt2k_2gS3PveXycXY4
references:
- https://www.kb.cert.org/vuls/id/166739
- https://www.se.com/us/en/faqs/FA156075/
- https://www.quorumcyber.com/threat-intelligence/zero-click-vulnerability-in-apc-smart-ups-and-smart-connect-devices/
- https://community.se.com/t5/APC-UPS-Data-Center-Enterprise/AP9617-NMC-Password-issue/td-p/333931
- https://www.se.com/eg/en/faqs/FA156167/
- http://cdn.cnetcontent.com/e3/b6/e3b6cea9-32e7-4956-afd2-64db71e7e547.pdf
- https://totalpowersolutions.ie/wp-content/uploads/NMC3_Security.pdf
---

# Schneider Electric APC NMC /Forms/login1 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0KNaFmh2dRrOe9o1zuyBEnHRJmS_ruEVfCCZMHykTOheo65GZIyYxrRO52Egt3VwEAsqZ-ktq4Gq5apH0Jl2MmfnhLhT8axpBCt2k_2gS3PveXycXY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Schneider Electric APC NMC
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

Schneider Electric APC Network Management Card（NMC）是施耐德电气公司推出的一款网络管理卡产品，专为 APC 不间断电源（UPS）和配电单元（PDU）设计。该产品提供基于 Web 的远程管理功能，包括电源监控、环境传感器监测、网络配置、固件升级和告警通知等核心功能。APC NMC 采用嵌入式 Web 服务器架构，支持通过浏览器或 SNMP 协议远程访问和管理设备，广泛应用于数据中心、服务器机房、网络机柜和关键电源保护场景。APC NMC 的 /Forms/login1 接口存在默认口令漏洞，系统使用了预设的默认管理员凭证（用户名 apc，密码 apc），攻击者可直接使用这些凭据登录系统，获取设备管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/166739
- https://www.se.com/us/en/faqs/FA156075/
- https://www.quorumcyber.com/threat-intelligence/zero-click-vulnerability-in-apc-smart-ups-and-smart-connect-devices/
- https://community.se.com/t5/APC-UPS-Data-Center-Enterprise/AP9617-NMC-Password-issue/td-p/333931
- https://www.se.com/eg/en/faqs/FA156167/
- http://cdn.cnetcontent.com/e3/b6/e3b6cea9-32e7-4956-afd2-64db71e7e547.pdf
- https://totalpowersolutions.ie/wp-content/uploads/NMC3_Security.pdf
