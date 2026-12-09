---
title: Cisco Application Policy Infrastructure Controller Enterprise Module 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: cisco
product: Cisco Application Policy Infrastructure Controller Enterprise Module
published: '2016-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JulqTdc4YnU0Tdjnov3LEdv_3iV-fAcObweD8QVLNztEp8Bw3GkLO3e4nV_VRL8ECdL3G0f5gTqCOXT4b6O0zCgxaZYLYbNg1AgZY9C_XF2hVTs7XoHbIZX5e1HwN_umBRZovjwVRLbkNGuwxfE4iVJi7WAfoA
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-apic.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160201-apic-em.html
- https://www.h3c.com/cn/d_201608/947554_30003_0.htm
- https://www.tenable.com/plugins/nessus/312159
- https://www.sentinelone.com/vulnerability-database/cve-2021-1580/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20171101-apicem.html
- https://zblog.zone.ci/?id=681179
- https://zone.ci/aliyun/ali_nvd/185595.html
- https://www.nsfocus.net/vulndb/58314
- https://www.rapid7.com/db/vulnerabilities/cisco-apic-cve-2020-3333/
---

# Cisco Application Policy Infrastructure Controller Enterprise Module 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JulqTdc4YnU0Tdjnov3LEdv_3iV-fAcObweD8QVLNztEp8Bw3GkLO3e4nV_VRL8ECdL3G0f5gTqCOXT4b6O0zCgxaZYLYbNg1AgZY9C_XF2hVTs7XoHbIZX5e1HwN_umBRZovjwVRLbkNGuwxfE4iVJi7WAfoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Application Policy Infrastructure Controller Enterprise Module
- **收录日期**：2016-08-19
- **PoC 状态**：Not yet public

## 描述

Cisco Application Policy Infrastructure Controller Enterprise Module（APIC-EM）是美国思科（Cisco）公司的一套提供了基于策略的用于自动配置端至端的基础设施控制器的应用程序。 Cisco APIC-EM 1.0版本中的Grapevine更新过程存在远程代码执行漏洞。远程攻击者可通过发送特制的‘upgrade’参数利用该漏洞以root权限执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-apic.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160201-apic-em.html
- https://www.h3c.com/cn/d_201608/947554_30003_0.htm
- https://www.tenable.com/plugins/nessus/312159
- https://www.sentinelone.com/vulnerability-database/cve-2021-1580/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20171101-apicem.html
- https://zblog.zone.ci/?id=681179
- https://zone.ci/aliyun/ali_nvd/185595.html
- https://www.nsfocus.net/vulndb/58314
- https://www.rapid7.com/db/vulnerabilities/cisco-apic-cve-2020-3333/
