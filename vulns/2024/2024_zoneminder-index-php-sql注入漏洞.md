---
title: ZoneMinder index.php SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: zoneminder
product: ZoneMinder
published: '2024-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mjaxnOtsQ34grpv3USLHk8DuWtwUVdV1JT63NEnQvUf5Pfs6lGnqK4BMSdGaJ8547XUxXfJYkR79q80
references:
- https://github.com/adysec/POC/blob/main/wpoc/ZoneMinder/ZoneMinder%E7%B3%BB%E7%BB%9Fsort%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8756.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/ZoneMinder/ZoneMinder%E7%B3%BB%E7%BB%9Fsort%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-99894
- https://avd.aliyun.com/detail?id=AVD-2024-51482
- https://www.codeant.ai/vulnerability-database/cve-2026-27470
- https://nvd.nist.gov/vuln/detail/CVE-2024-51482
- https://github.com/ZoneMinder/zoneminder/security/advisories/GHSA-qm8h-3xvf-m7j3
- https://github.com/ZoneMinder/zoneminder/security/advisories/GHSA-9cmr-7437-v9fj
- https://github.com/kocaemre/CVE-2026-27470
- https://security.snyk.io/vuln/SNYK-DEBIAN12-ZONEMINDER-3335967
- https://vuldb.com/vuln/274219
- https://pentest-tools.com/vulnerabilities-exploits/zoneminder-sql-injection_23697
- https://www.exploit-db.com/exploits/41239
- https://www.incibe.es/index.php/en/incibe-cert/early-warning/vulnerabilities/cve-2024-43360
---

# ZoneMinder index.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mjaxnOtsQ34grpv3USLHk8DuWtwUVdV1JT63NEnQvUf5Pfs6lGnqK4BMSdGaJ8547XUxXfJYkR79q80) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：ZoneMinder
- **收录日期**：2024-08-17
- **PoC 状态**：Not yet public

## 描述

ZoneMinder存在sql注入漏洞，该漏洞是由于index.php接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/ZoneMinder/ZoneMinder%E7%B3%BB%E7%BB%9Fsort%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8756.html
- https://github.com/Sec-Fork/POC-20250106/blob/main/ZoneMinder/ZoneMinder%E7%B3%BB%E7%BB%9Fsort%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-99894
- https://avd.aliyun.com/detail?id=AVD-2024-51482
- https://www.codeant.ai/vulnerability-database/cve-2026-27470
- https://nvd.nist.gov/vuln/detail/CVE-2024-51482
- https://github.com/ZoneMinder/zoneminder/security/advisories/GHSA-qm8h-3xvf-m7j3
- https://github.com/ZoneMinder/zoneminder/security/advisories/GHSA-9cmr-7437-v9fj
- https://github.com/kocaemre/CVE-2026-27470
- https://security.snyk.io/vuln/SNYK-DEBIAN12-ZONEMINDER-3335967
- https://vuldb.com/vuln/274219
- https://pentest-tools.com/vulnerabilities-exploits/zoneminder-sql-injection_23697
- https://www.exploit-db.com/exploits/41239
- https://www.incibe.es/index.php/en/incibe-cert/early-warning/vulnerabilities/cve-2024-43360
