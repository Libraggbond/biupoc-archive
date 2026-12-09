---
title: Cisco Firepower Management Center和ASA 5500-X Series with FirePOWER Services 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: cisco
product: Cisco Firepower Management Center
published: '2016-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q3Q8YeWGVxzT65VAFiIEsJowX8MVsehGnPGDWHYBPUAzYfnwzjh77y2kxW5Nw5k_tLRGY4F95DubFfTciJbkcYr2emtLMKuXDF5OAO70l-HjakopbLi7m4hq0tmy0dHl8xFemIrvtRbtYG3ekBh17Iu2-Mc0BHTglQ
references:
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-z5xP8EUB
- https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-http-code-exec-WmfP3h3O
- https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories/multiple-vulnerabilities-affecting-cisco-asa-5500-x-series-devices
- https://cve.imfht.com/detail/CVE-2016-1457
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-radius-rce-TNBKf79
- https://www.zscaler.com/blogs/security-research/critical-remote-code-execution-vulnerability-cisco-secure-firewall
- https://arcticwolf.com/resources/blog/cve-2025-20265/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-fmc.html
---

# Cisco Firepower Management Center和ASA 5500-X Series with FirePOWER Services 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q3Q8YeWGVxzT65VAFiIEsJowX8MVsehGnPGDWHYBPUAzYfnwzjh77y2kxW5Nw5k_tLRGY4F95DubFfTciJbkcYr2emtLMKuXDF5OAO70l-HjakopbLi7m4hq0tmy0dHl8xFemIrvtRbtYG3ekBh17Iu2-Mc0BHTglQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Firepower Management Center
- **收录日期**：2016-08-19
- **PoC 状态**：Not yet public

## 描述

Cisco Firepower Management Center和Cisco ASA 5500-X Series with FirePOWER Services都是美国思科（Cisco）公司的新一代防火墙软件。 Cisco Firepower Management Center和Cisco ASA 5500-X Series with FirePOWER Services中的web-based GUI存在远程命令执行漏洞。远程攻击者可通过发送HTTP请求利用该漏洞以root权限执行任意命令。以下版本受到影响：Cisco Firepower Management Center和ASA 5500-X Series with FirePOWER Services 5.4.0，5.3.1，5.3.0.4，5.2.0，4.10.3.9。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-rce-NKhnULJh
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-webvpn-z5xP8EUB
- https://sec.cloudapps.cisco.com/security/center/resources/asa_ftd_continued_attacks
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-http-code-exec-WmfP3h3O
- https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories/multiple-vulnerabilities-affecting-cisco-asa-5500-x-series-devices
- https://cve.imfht.com/detail/CVE-2016-1457
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc-radius-rce-TNBKf79
- https://www.zscaler.com/blogs/security-research/critical-remote-code-execution-vulnerability-cisco-secure-firewall
- https://arcticwolf.com/resources/blog/cve-2025-20265/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160817-fmc.html
