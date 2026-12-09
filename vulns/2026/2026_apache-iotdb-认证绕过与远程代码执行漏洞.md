---
title: Apache IoTDB 认证绕过与远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache IoTDB
published: '2026-08-18 17:13:06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K8sTWRMO66qBzfL80WdyB1N1x5I0a5pCzAPmDUtgfH2z7J8yKm1ELG-KfdpzJlUHfpusSZ1zae8QDrPw0EHkxEyjWnTG86EQChsIquotxA
references:
- http://zone.ci/secarticles/wx/556880.html
- https://35.253.112.49/cve-2025-48459-apache-iotdb-unsafe-deserialization/
- https://cn-sec.com/archives/1637070.html
- https://github.com/advisories/GHSA-f4rq-f4j9-f6rm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/Apache-IoTDB-UDF-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-24780.md
- https://github.com/dinosn/iotdb-2.0.10-security
- https://www.nosec.org/home/detail/4582.html
- https://cn-sec.com/archives/4065529.html
- https://seclists.org/oss-sec/2025/q2/140
- https://www.sentinelone.com/vulnerability-database/cve-2026-24713/
- https://app.opencve.io/cve/?product=iotdb&vendor=apache
- https://www.freebuf.com/articles/vuls/458177.html
- https://advisory.eventussecurity.com/advisory/apache-iotdb-flaws-enable-data-exposure-and-rce/
- https://github.com/advisories/GHSA-rxgg-273w-rfw7
- https://cn-sec.com/archives/2409291.html
---

# Apache IoTDB 认证绕过与远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K8sTWRMO66qBzfL80WdyB1N1x5I0a5pCzAPmDUtgfH2z7J8yKm1ELG-KfdpzJlUHfpusSZ1zae8QDrPw0EHkxEyjWnTG86EQChsIquotxA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache IoTDB
- **收录日期**：2026-08-18 17:13:06
- **PoC 状态**：Not yet public

## 描述

Apache IoTDB 存在未认证远程代码执行漏洞，攻击者可利用管道同步机制的认证与授权缺陷，在无需凭据的情况下加载恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/secarticles/wx/556880.html
- https://35.253.112.49/cve-2025-48459-apache-iotdb-unsafe-deserialization/
- https://cn-sec.com/archives/1637070.html
- https://github.com/advisories/GHSA-f4rq-f4j9-f6rm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/database/Apache-IoTDB-UDF-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2024-24780.md
- https://github.com/dinosn/iotdb-2.0.10-security
- https://www.nosec.org/home/detail/4582.html
- https://cn-sec.com/archives/4065529.html
- https://seclists.org/oss-sec/2025/q2/140
- https://www.sentinelone.com/vulnerability-database/cve-2026-24713/
- https://app.opencve.io/cve/?product=iotdb&vendor=apache
- https://www.freebuf.com/articles/vuls/458177.html
- https://advisory.eventussecurity.com/advisory/apache-iotdb-flaws-enable-data-exposure-and-rce/
- https://github.com/advisories/GHSA-rxgg-273w-rfw7
- https://cn-sec.com/archives/2409291.html
