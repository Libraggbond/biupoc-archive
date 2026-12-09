---
title: Cisco TelePresence Management Suite 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Cisco TelePresence Management Suite
published: '2025-03-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FFDVffxxabYsvXdJj-Mcgiriboha3aqY682xUGE4VIrVh-9gjiRdvG-6pq7Klbp8fkuRzPwatedQgHkNe_qYkn4A99lUua0KLkTeyGCnNkZ5
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20831
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-tms-xss-vuln-WbTcYwxG
- https://nvd.nist.gov/vuln/detail/CVE-2025-20208
- https://www.tenable.com/plugins/nessus/129948
- https://cve.imfht.com/detail/CVE-2021-34760
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-tms-portal-xss-AXNeVg3s
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190206-tms-xss.html
- https://avd.aliyun.com/detail?id=AVD-2020-3185
- https://nvd.nist.gov/vuln/detail/CVE-2023-20249
- https://www.tenable.com/plugins/nessus/192944
---

# Cisco TelePresence Management Suite 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FFDVffxxabYsvXdJj-Mcgiriboha3aqY682xUGE4VIrVh-9gjiRdvG-6pq7Klbp8fkuRzPwatedQgHkNe_qYkn4A99lUua0KLkTeyGCnNkZ5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cisco TelePresence Management Suite
- **收录日期**：2025-03-08
- **PoC 状态**：Not yet public

## 描述

Cisco TelePresence Management Suite（TMS）是美国思科（Cisco）公司的一套视频会议解决方案管理套件。该产品主要用于部署大规模远程和本地视频会议，并提供联系人管理和集中配置管理。 Cisco TelePresence Management Suite存在跨站脚本漏洞，该漏洞源于输入验证不足，从而导致跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2024-20831
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-tms-xss-vuln-WbTcYwxG
- https://nvd.nist.gov/vuln/detail/CVE-2025-20208
- https://www.tenable.com/plugins/nessus/129948
- https://cve.imfht.com/detail/CVE-2021-34760
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-tms-portal-xss-AXNeVg3s
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190206-tms-xss.html
- https://avd.aliyun.com/detail?id=AVD-2020-3185
- https://nvd.nist.gov/vuln/detail/CVE-2023-20249
- https://www.tenable.com/plugins/nessus/192944
