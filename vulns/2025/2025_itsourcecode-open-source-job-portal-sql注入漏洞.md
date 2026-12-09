---
title: itsourcecode Open Source Job Portal SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: itsourcecode
published: '2025-10-01 00:05:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SBsVHinD0r_j0P_NSlvL7Y1Je4BGw7rHmNZbXZpPjyyAT5kEcxoAwHxa49tElIxMzOODUIBX9UGVPLOvMV5ipv_nEpsn_10b_w
references:
- https://github.com/yihaofuweng/cve/issues/35
- https://www.sentinelone.com/vulnerability-database/cve-2025-11101/
- https://nvd.nist.gov/vuln/detail/CVE-2025-10834
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-39751
- https://github.com/yihaofuweng/cve/issues/30
- https://github.com/yihaofuweng/cve/issues/37
- https://www.sentinelone.com/vulnerability-database/cve-2025-10834/
- https://cve.imfht.com/detail/CVE-2025-11101?lang=en
- https://github.com/advisories/GHSA-697c-9qwg-9j3w
- https://nvd.nist.gov/vuln/detail/CVE-2025-11088
---

# itsourcecode Open Source Job Portal SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SBsVHinD0r_j0P_NSlvL7Y1Je4BGw7rHmNZbXZpPjyyAT5kEcxoAwHxa49tElIxMzOODUIBX9UGVPLOvMV5ipv_nEpsn_10b_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：itsourcecode
- **收录日期**：2025-10-01 00:05:07
- **PoC 状态**：Not yet public

## 描述

itsourcecode Open Source Job Portal是itsourcecode开源的一个企业门户站点。 itsourcecode Open Source Job Portal 1.0版本存在SQL注入漏洞，该漏洞源于对文件/admin/employee/index.php中参数ID的错误操作，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/yihaofuweng/cve/issues/35
- https://www.sentinelone.com/vulnerability-database/cve-2025-11101/
- https://nvd.nist.gov/vuln/detail/CVE-2025-10834
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-39751
- https://github.com/yihaofuweng/cve/issues/30
- https://github.com/yihaofuweng/cve/issues/37
- https://www.sentinelone.com/vulnerability-database/cve-2025-10834/
- https://cve.imfht.com/detail/CVE-2025-11101?lang=en
- https://github.com/advisories/GHSA-697c-9qwg-9j3w
- https://nvd.nist.gov/vuln/detail/CVE-2025-11088
