---
title: Cisco APIC 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: cisco
product: CiscoAPIC
published: '2025-03-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Yql2JprRkddA82tU3xbWfsx58hsEd1yLkPqi-6tN3Rg2qhoLjWmiAEa2enNgEXvEvhk13T__Gd4
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-apic-multi-vulns-9ummtg5
- https://cve.imfht.com/detail/CVE-2025-20117
- https://nvd.nist.gov/vuln/detail/CVE-2025-20117
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-capic-mdvul-HBsJBuvW.html
- https://zone.ci/aliyun/ali_nvd/179300.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-1580/
- https://cert.kenet.or.ke/cve-2025-20117-cisco-apic-cli-command-injection-vulnerability
- https://cve.imfht.com/product/Cisco%20Application%20Policy%20Infrastructure%20Controller%20(APIC)
- https://www.tenablecloud.cn/plugins/nessus/152936
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-68725
---

# Cisco APIC 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yql2JprRkddA82tU3xbWfsx58hsEd1yLkPqi-6tN3Rg2qhoLjWmiAEa2enNgEXvEvhk13T__Gd4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：CiscoAPIC
- **收录日期**：2025-03-01
- **PoC 状态**：Not yet public

## 描述

Cisco APIC是美国思科（Cisco）公司的一款用于 Cisco ACI 交换矩阵自动化和管理的软件。可进行策略实施、健康监控、网络配置等。 Cisco APIC存在命令注入漏洞，该漏洞源于CLI命令参数验证不足，允许本地认证用户以root权限执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-apic-multi-vulns-9ummtg5
- https://cve.imfht.com/detail/CVE-2025-20117
- https://nvd.nist.gov/vuln/detail/CVE-2025-20117
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-capic-mdvul-HBsJBuvW.html
- https://zone.ci/aliyun/ali_nvd/179300.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-1580/
- https://cert.kenet.or.ke/cve-2025-20117-cisco-apic-cli-command-injection-vulnerability
- https://cve.imfht.com/product/Cisco%20Application%20Policy%20Infrastructure%20Controller%20(APIC)
- https://www.tenablecloud.cn/plugins/nessus/152936
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-68725
