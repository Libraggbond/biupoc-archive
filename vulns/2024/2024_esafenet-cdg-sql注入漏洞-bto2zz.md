---
title: EsafeNet CDG SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: esafenet
product: EsafeNet CDG
published: '2024-11-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bto2Zzi0W91BFvcGIG9JRCS9zjDO7id1pCt-4UHQ-_gZhPebMaIaDsQxrgMpUOEs2Rd16bE
references:
- https://www.sentinelone.com/vulnerability-database/cve-2024-10377/
- https://vuldb.com/submit/420914
- https://github.com/advisories/GHSA-r8j4-h2xg-f955
- https://nvd.nist.gov/vuln/detail/CVE-2024-46510
- https://vulners.com/cnnvd/CNNVD-202410-3582
- https://www.nsfocus.net/vulndb/113985
- https://cve.imfht.com/detail/CVE-2024-10500
- https://avd.aliyun.com/detail?id=AVD-2025-3400
- https://vuldb.com/zh/?id.303646
- https://www.knowsafe.com/ti/info/0/993933
- https://security.zone.ci/aliyun/ali_nvd/396311.html
- https://avd.aliyun.com/detail?id=AVD-2024-42885
- https://vuldb.com/zh/?id.280922
- https://cert.kenet.or.ke/cve-2024-10660-esafenet-cdg-sql-injection-vulnerability
---

# EsafeNet CDG SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bto2Zzi0W91BFvcGIG9JRCS9zjDO7id1pCt-4UHQ-_gZhPebMaIaDsQxrgMpUOEs2Rd16bE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：EsafeNet CDG
- **收录日期**：2024-11-02
- **PoC 状态**：Not yet public

## 描述

EsafeNet CDG是中国亿赛通（EsafeNet）公司的一套文档安全管理系统。 EsafeNet CDG存在SQL注入漏洞，该漏洞源于文件/com/esafenet/servlet/system/EncryptPolicyTypeService.java的参数id会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2024-10377/
- https://vuldb.com/submit/420914
- https://github.com/advisories/GHSA-r8j4-h2xg-f955
- https://nvd.nist.gov/vuln/detail/CVE-2024-46510
- https://vulners.com/cnnvd/CNNVD-202410-3582
- https://www.nsfocus.net/vulndb/113985
- https://cve.imfht.com/detail/CVE-2024-10500
- https://avd.aliyun.com/detail?id=AVD-2025-3400
- https://vuldb.com/zh/?id.303646
- https://www.knowsafe.com/ti/info/0/993933
- https://security.zone.ci/aliyun/ali_nvd/396311.html
- https://avd.aliyun.com/detail?id=AVD-2024-42885
- https://vuldb.com/zh/?id.280922
- https://cert.kenet.or.ke/cve-2024-10660-esafenet-cdg-sql-injection-vulnerability
