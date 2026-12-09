---
title: Cisco Evolved Programmable Network Manager和Cisco Prime Infrastructure 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: cisco
product: Cisco Prime Infrastructure
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LVH08aFJSbBWj7giPRU13qQOKqZEYl7i7z0eYrCd95a0kx7OTkp-AWM5ZmqLetrOkpgajBEfzuq5zsiBQbk0wq6CGtVjNHOSQPpScbRYmExiUmt_4OE6OBVyFu1ChDVsfrGozBmpXyvRTQb5FHd6DyI
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-epnm-pi-stored-xss-GEkX8yWK
- https://www.tenable.com/plugins/nessus/173977
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-epnm-xss-P8fBz2FW
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-epnm-pi-stored-xss-GEkX8yWK.html
- https://securethinklab.com/blog/2025-09-23-cisco-multiple-cves/
- https://poseidon-us.com/2026/01/15/cisco-evolved-programmable-network-manager-and-cisco-prime-infrastructure-stored-cross-site-scripting-vulnerability-2/
- https://nvd.nist.gov/vuln/detail/CVE-2025-20270
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-epnm-storedxss-tTjO62r
- https://www.tenable.com/plugins/nessus/240235
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-xss-bYeVKCD
- https://www.sentinelone.com/vulnerability-database/cve-2026-20111/
- https://poseidon-us.com/2026/02/04/cisco-prime-infrastructure-stored-cross-site-scripting-vulnerability/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-epnmpi-sxss-GSScPGY4.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-20123/
---

# Cisco Evolved Programmable Network Manager和Cisco Prime Infrastructure 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LVH08aFJSbBWj7giPRU13qQOKqZEYl7i7z0eYrCd95a0kx7OTkp-AWM5ZmqLetrOkpgajBEfzuq5zsiBQbk0wq6CGtVjNHOSQPpScbRYmExiUmt_4OE6OBVyFu1ChDVsfrGozBmpXyvRTQb5FHd6DyI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cisco Prime Infrastructure
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

Cisco Evolved Programmable Network Manager和Cisco Prime Infrastructure都是美国思科（Cisco）公司的产品。Cisco Evolved Programmable Network Manager是一套网络管理解决方案。Cisco Prime Infrastructure是一个应用软件。用于简化无线和有线网络的管理。 Cisco Evolved Programmable Network Manager和Cisco Prime Infrastructure存在跨站脚本漏洞，该漏洞源于基于Web的管理界面没有正确验证用户提供的输入。经过身份验证的低权限远程攻击者对该界面的用户发起存储的跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-epnm-pi-stored-xss-GEkX8yWK
- https://www.tenable.com/plugins/nessus/173977
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-epnm-xss-P8fBz2FW
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-epnm-pi-stored-xss-GEkX8yWK.html
- https://securethinklab.com/blog/2025-09-23-cisco-multiple-cves/
- https://poseidon-us.com/2026/01/15/cisco-evolved-programmable-network-manager-and-cisco-prime-infrastructure-stored-cross-site-scripting-vulnerability-2/
- https://nvd.nist.gov/vuln/detail/CVE-2025-20270
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-epnm-storedxss-tTjO62r
- https://www.tenable.com/plugins/nessus/240235
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-pi-xss-bYeVKCD
- https://www.sentinelone.com/vulnerability-database/cve-2026-20111/
- https://poseidon-us.com/2026/02/04/cisco-prime-infrastructure-stored-cross-site-scripting-vulnerability/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-epnmpi-sxss-GSScPGY4.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-20123/
