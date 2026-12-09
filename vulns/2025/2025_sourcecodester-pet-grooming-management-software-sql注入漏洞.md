---
title: SourceCodester Pet Grooming Management Software SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SourceCodester Pet Grooming Management Software
published: '2025-09-22 00:22:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/46LRWrQblU4EWc2LFF0VonRPAGtsACmpUR3cp8Yo9zPxE57sBSLc4R_yssk1YjUwdfrwYY07qApDVj3OevzwzndZy7pytMUwF7iQeIFSqxqFO9EqHf7V4g
references:
- https://vulners.com/cve/CVE-2025-11057
- https://github.com/advisories/GHSA-r3mh-p4fx-4894
- https://seclens.info/bulletins/265769
- https://www.redpacketsecurity.com/cve-alert-cve-2025-11057-sourcecodester-pet-grooming-management-software/
- https://euvd.enisa.europa.eu/vulnerability/EUVD-2025-30833
- https://github.com/advisories/GHSA-rw95-j4mf-9425
- https://nvd.nist.gov/vuln/detail/CVE-2026-7447
- https://stack.watch/vuln/CVE-2026-7447/
- https://github.com/advisories/GHSA-vm87-89vh-hvxf
- https://cve.imfht.com/intel/454725?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-10087
- https://app.opencve.io/cve/?vendor=sourcecodester&product=pet_grooming_management_software
---

# SourceCodester Pet Grooming Management Software SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/46LRWrQblU4EWc2LFF0VonRPAGtsACmpUR3cp8Yo9zPxE57sBSLc4R_yssk1YjUwdfrwYY07qApDVj3OevzwzndZy7pytMUwF7iQeIFSqxqFO9EqHf7V4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SourceCodester Pet Grooming Management Software
- **收录日期**：2025-09-22 00:22:31
- **PoC 状态**：Not yet public

## 描述

SourceCodester Pet Grooming Management Software是SourceCodester开源的一个宠物美容管理系统。 SourceCodester Pet Grooming Management Software 1.0版本存在SQL注入漏洞，该漏洞源于对文件/admin/operation/paid.php中参数insta_amt的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/cve/CVE-2025-11057
- https://github.com/advisories/GHSA-r3mh-p4fx-4894
- https://seclens.info/bulletins/265769
- https://www.redpacketsecurity.com/cve-alert-cve-2025-11057-sourcecodester-pet-grooming-management-software/
- https://euvd.enisa.europa.eu/vulnerability/EUVD-2025-30833
- https://github.com/advisories/GHSA-rw95-j4mf-9425
- https://nvd.nist.gov/vuln/detail/CVE-2026-7447
- https://stack.watch/vuln/CVE-2026-7447/
- https://github.com/advisories/GHSA-vm87-89vh-hvxf
- https://cve.imfht.com/intel/454725?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-10087
- https://app.opencve.io/cve/?vendor=sourcecodester&product=pet_grooming_management_software
