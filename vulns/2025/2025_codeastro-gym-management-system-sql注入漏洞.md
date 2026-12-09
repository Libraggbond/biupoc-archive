---
title: CodeAstro Gym Management System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: CodeAstro Gym Management System
published: '2025-10-14 01:03:22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VCvMT0bt9W6VCKEMmD9Ni4gRvT4POLES2EQB-ysfUJwNCyV6lUnFDccPMXfB-FEknATaIHmYBissIsMArdPFjWRTQGCuYemn
references:
- https://github.com/yihaofuweng/cve/issues/54
- https://www.cvedetails.com/cve/CVE-2025-11588/
- https://cvefeed.io/vuln/detail/CVE-2025-12242
- https://www.redpacketsecurity.com/cve-alert-cve-2025-12261-codeastro-gym-management-system/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-43898
- https://github.com/advisories/GHSA-xqrc-4v76-jfhh
- https://radar.offseq.com/threat/cve-2025-12242-sql-injection-in-codeastro-gym-mana-8cac826c
- https://nvd.nist.gov/vuln/detail/CVE-2025-11591
- https://github.com/advisories/GHSA-jxvf-842c-pjmw
- https://vuldb.com/vuln/329932
- https://nvd.nist.gov/vuln/detail/CVE-2025-12609
- https://cve.imfht.com/intel/511893
---

# CodeAstro Gym Management System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VCvMT0bt9W6VCKEMmD9Ni4gRvT4POLES2EQB-ysfUJwNCyV6lUnFDccPMXfB-FEknATaIHmYBissIsMArdPFjWRTQGCuYemn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：CodeAstro Gym Management System
- **收录日期**：2025-10-14 01:03:22
- **PoC 状态**：Not yet public

## 描述

CodeAstro Gym Management System是CodeAstro的一个健身房管理系统。 CodeAstro Gym Management System 1.0版本存在SQL注入漏洞，该漏洞源于对文件/customer/index.php中参数fullname的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/54
- https://www.cvedetails.com/cve/CVE-2025-11588/
- https://cvefeed.io/vuln/detail/CVE-2025-12242
- https://www.redpacketsecurity.com/cve-alert-cve-2025-12261-codeastro-gym-management-system/
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-43898
- https://github.com/advisories/GHSA-xqrc-4v76-jfhh
- https://radar.offseq.com/threat/cve-2025-12242-sql-injection-in-codeastro-gym-mana-8cac826c
- https://nvd.nist.gov/vuln/detail/CVE-2025-11591
- https://github.com/advisories/GHSA-jxvf-842c-pjmw
- https://vuldb.com/vuln/329932
- https://nvd.nist.gov/vuln/detail/CVE-2025-12609
- https://cve.imfht.com/intel/511893
