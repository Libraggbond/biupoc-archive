---
title: SourceCodester Clinics Patient Management System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: SourceCodester Clinics Patient Management System
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Y-zV8ijG75QmIro5fLOIIjfJ0GpsHbcaOq7xg7Q0sEV4Dd9V8ygE1T8I9kU0xSNcD8JT12GiHZwD1J-3hZjWy2HCEJ0Zp1mPMFv7zMhfGGIM9D5e1iQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-7750
- https://vuldb.com/?id.274369
- https://nvd.nist.gov/vuln/detail/CVE-2024-7454
- https://www.sentinelone.com/vulnerability-database/cve-2024-7454/
- https://vuldb.com/?ctiid.273548
- https://github.com/Wsstiger/cve/blob/main/Clinic's_sql.md
- https://github.com/lche511/cve/blob/main/sql.md
- https://vuldb.com/?submit.378107
- https://github.com/FF9118/bug_report/blob/main/vendors/oretnom23/clinics-patient-management-system/SQLi-1.md
- https://github.com/advisories/GHSA-x784-p7w9-pf32
- https://github.com/CyberThoth/CVE/blob/main/CVE/Clinic's%20Patient%20Management%20System/SQLi/POC.md
- https://www.knowsafe.com/ti/info/0/987382
- https://www.nsfocus.net/vulndb/110271
- https://vuldb.com/?id.273548
- https://radicalnotion.ai/vendor/sourcecodester/clinics-patient-management-system
- https://github.com/Pingxy/cve/blob/main/sql.md
- https://github.com/Xu-Mingming/cve/blob/main/sql3.md
- https://github.com/advisories/GHSA-f8h9-f9q4-496j
- https://www.exploit-db.com/exploits/51779
- https://vuldb.com/vuln/274373
- https://cve.imfht.com/detail/CVE-2024-7930
- https://github.com/advisories/GHSA-w74x-x8mc-wwg6
---

# SourceCodester Clinics Patient Management System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y-zV8ijG75QmIro5fLOIIjfJ0GpsHbcaOq7xg7Q0sEV4Dd9V8ygE1T8I9kU0xSNcD8JT12GiHZwD1J-3hZjWy2HCEJ0Zp1mPMFv7zMhfGGIM9D5e1iQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：SourceCodester Clinics Patient Management System
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

SourceCodester Clinics Patient Management System是SourceCodester公司的一个诊所患者管理系统。 SourceCodester Clinics Patient Management System 1.0版本存在SQL注入漏洞，该漏洞源于文件patients.php的patient_name函数，该操作会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-7750
- https://vuldb.com/?id.274369
- https://nvd.nist.gov/vuln/detail/CVE-2024-7454
- https://www.sentinelone.com/vulnerability-database/cve-2024-7454/
- https://vuldb.com/?ctiid.273548
- https://github.com/Wsstiger/cve/blob/main/Clinic's_sql.md
- https://github.com/lche511/cve/blob/main/sql.md
- https://vuldb.com/?submit.378107
- https://github.com/FF9118/bug_report/blob/main/vendors/oretnom23/clinics-patient-management-system/SQLi-1.md
- https://github.com/advisories/GHSA-x784-p7w9-pf32
- https://github.com/CyberThoth/CVE/blob/main/CVE/Clinic's%20Patient%20Management%20System/SQLi/POC.md
- https://www.knowsafe.com/ti/info/0/987382
- https://www.nsfocus.net/vulndb/110271
- https://vuldb.com/?id.273548
- https://radicalnotion.ai/vendor/sourcecodester/clinics-patient-management-system
- https://github.com/Pingxy/cve/blob/main/sql.md
- https://github.com/Xu-Mingming/cve/blob/main/sql3.md
- https://github.com/advisories/GHSA-f8h9-f9q4-496j
- https://www.exploit-db.com/exploits/51779
- https://vuldb.com/vuln/274373
- https://cve.imfht.com/detail/CVE-2024-7930
- https://github.com/advisories/GHSA-w74x-x8mc-wwg6
