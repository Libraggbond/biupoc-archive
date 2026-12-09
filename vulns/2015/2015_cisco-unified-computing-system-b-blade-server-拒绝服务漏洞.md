---
title: Cisco Unified Computing System B Blade Server 拒绝服务漏洞
cve: ''
severity: 中危
type: 拒绝服务
vendor: cisco
product: Cisco Unified Computing System
published: '2015-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ebKu3qsRKtYXFIn7dkN41KOHDYu0_tsbA2QJL5jof8k6KCm8oCPEbToonbLpAVfia0k7F5r3McPHIdV_8401uuQm985NwkC6-4fnKMmorazAs2hYpyz95Ig
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20151006-ucs.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-4265
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20151006-ucs
- https://www.cisco.com/c/en/us/support/servers-unified-computing/ucs-b-series-blade-server-software/series.html
---

# Cisco Unified Computing System B Blade Server 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ebKu3qsRKtYXFIn7dkN41KOHDYu0_tsbA2QJL5jof8k6KCm8oCPEbToonbLpAVfia0k7F5r3McPHIdV_8401uuQm985NwkC6-4fnKMmorazAs2hYpyz95Ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：拒绝服务
- **影响产品**：Cisco Unified Computing System
- **收录日期**：2015-10-12
- **PoC 状态**：Not yet public

## 描述

Cisco Unified Computing System（UCS）B Blade Server是美国思科（Cisco）公司的一套运行于B系列刀片式服务器中的统一计算系统。 Cisco UCS B Blade Server Software 2.2.6之前2.2.x版本中存在安全漏洞。本地攻击者可通过在Inter-IC (I2C)总线上发送特制的数据包利用该漏洞造成拒绝服务（主机操作系统或BMC挂起）。以下型号受到影响;Cisco UCS B200 M3 Blade Server，B420 M3 Blade Server，B22 M3 Blade Server，B260 M4 Blade Server，B460 M4 Blade Server。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20151006-ucs.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-4265
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20151006-ucs
- https://www.cisco.com/c/en/us/support/servers-unified-computing/ucs-b-series-blade-server-software/series.html
