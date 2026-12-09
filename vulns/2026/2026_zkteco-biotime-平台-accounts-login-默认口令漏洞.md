---
title: ZKTeco BioTime 平台 /accounts/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: zkteco
product: ZKTeco BioTime
published: '2026-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qgsP8CF2eML5nnt02L8YpwHIapCmZVBkLjcs2rMX1dsT55_zd7wJo_q1-2MO8Lg11BODA38xmFYTWrPkQMo2PvUaIZyVfV2jxn5IvoA4ntsXYXM
references:
- https://secalerts.co/vulnerability/CVE-2024-13966
- https://cve.circl.lu/vuln/cve-2024-13966
- https://cve.imfht.com/detail/CVE-2024-13966
- https://securityvulnerability.io/vulnerability/CVE-2024-13966
- https://www.cve.org/CVERecord?id=CVE-2024-13966
- https://github.com/advisories/GHSA-fqmr-rqgw-fg3q
- https://app.opencve.io/cve/CVE-2024-13966
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2024-13966
- https://feedly.com/cve/CVE-2024-13966
- https://avd.aquasec.com/nvd/2024/cve-2024-13966/
- https://www.cvedetails.com/cve/CVE-2024-13966/
- https://krashconsulting.com/fury-of-fingers-biotime-rce/
- https://www.tenable.com/cve/CVE-2024-13966
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-23021
- https://cvedb.shodan.io/dashboard/cve/CVE-2024-13966
- https://www.zkteco.com/en/Security_Bulletinsibs/18
- https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/IT/white/2025/va-25-148-01.json
- https://nvd.nist.gov/vuln/detail/CVE-2024-13966
- https://www.knowsafe.com/ti/info/0/996843
---

# ZKTeco BioTime 平台 /accounts/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qgsP8CF2eML5nnt02L8YpwHIapCmZVBkLjcs2rMX1dsT55_zd7wJo_q1-2MO8Lg11BODA38xmFYTWrPkQMo2PvUaIZyVfV2jxn5IvoA4ntsXYXM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：ZKTeco BioTime
- **收录日期**：2026-08-07
- **PoC 状态**：Not yet public

## 描述

ZKTeco BioTime 是熵基科技推出的一套用于人员考勤门禁的管理系统，提供生物识别终端对接、排班考勤、权限管控、报表导出等功能。ZKTeco BioTime/accounts/login存在默认口令漏洞，使用默认的用户名admin和密码admin即可成功登录，攻击者无需身份验证即可轻松访问系统，获取敏感信息或执行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://secalerts.co/vulnerability/CVE-2024-13966
- https://cve.circl.lu/vuln/cve-2024-13966
- https://cve.imfht.com/detail/CVE-2024-13966
- https://securityvulnerability.io/vulnerability/CVE-2024-13966
- https://www.cve.org/CVERecord?id=CVE-2024-13966
- https://github.com/advisories/GHSA-fqmr-rqgw-fg3q
- https://app.opencve.io/cve/CVE-2024-13966
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2024-13966
- https://feedly.com/cve/CVE-2024-13966
- https://avd.aquasec.com/nvd/2024/cve-2024-13966/
- https://www.cvedetails.com/cve/CVE-2024-13966/
- https://krashconsulting.com/fury-of-fingers-biotime-rce/
- https://www.tenable.com/cve/CVE-2024-13966
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-23021
- https://cvedb.shodan.io/dashboard/cve/CVE-2024-13966
- https://www.zkteco.com/en/Security_Bulletinsibs/18
- https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/IT/white/2025/va-25-148-01.json
- https://nvd.nist.gov/vuln/detail/CVE-2024-13966
- https://www.knowsafe.com/ti/info/0/996843
