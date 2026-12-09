---
title: 'apache-couchdb-unauth: Apache CouchDB - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache CouchDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-couchdb-unauth.yaml
biupoc_url: https://poc.biu.life/ti/tSPPm9VfY8MKnkpIVMq25DbJD55sRkTS_Ea7PZJYMaCPCisZCox6SoWegiZKvQWAQBoFaRa4KKYtlORbezQrASIJAbiiYEm4s66HmhE
references:
- https://www.tenable.com/plugins/nessus/45434
- https://nvd.nist.gov/vuln/detail/CVE-2022-24706
- https://docs.couchdb.org/en/stable/cve/2017-12635.html
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/Apache_CouchDB_Unauth.json
- https://www.sentinelone.com/vulnerability-database/cve-2022-24706/
- https://www.exploit-db.com/exploits/44913
- https://nvd.nist.gov/vuln/detail/CVE-2018-17188
- https://s4e.io/tools/apache-couchdb-unauthenticated-access-scanner
- https://www.acunetix.com/vulnerabilities/web/couchdb-rest-api-publicly-accessible/
- https://vulners.com/nessus/COUCHDB_ADMIN_ACCESS.NASL
---

# apache-couchdb-unauth: Apache CouchDB - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tSPPm9VfY8MKnkpIVMq25DbJD55sRkTS_Ea7PZJYMaCPCisZCox6SoWegiZKvQWAQBoFaRa4KKYtlORbezQrASIJAbiiYEm4s66HmhE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache CouchDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache CouchDB is exposed to external users.

## PoC

```yaml
id: apache-couchdb-unauth

info:
  name: Apache CouchDB - Unauthenticated Access
  author: SleepingBag945
  severity: high
  description: Apache CouchDB is exposed to external users.
  reference:
    - https://github.com/ax1sX/SecurityList/blob/main/Database/CouchDB.md
    - https://github.com/taomujian/linbing/blob/master/python/app/plugins/http/CouchDB/Couchdb_Unauthorized.py
    - https://github.com/mubix/tools/blob/master/nmap/scripts/couchdb-stats.nse
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"CouchDB"
    fofa-query: app="APACHE-CouchDB"
  tags: apache,couchdb,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_config"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body,"httpd_design_handlers") && contains(body,"external_manager")'
        condition: and
# digest: 4a0a00473045022007e0ef247d8c4b39c436e3f075855dc0a1de479ca0417e97d368bced20dc85b4022100e3355fb5b58c6022695f28a05a8fe6d9c38ec8ac553e16e94908a9308d147c4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-couchdb-unauth-apache-couchdb-unauthenticated-access.yaml`](../../pocs/2025/2025_apache-couchdb-unauth-apache-couchdb-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-couchdb-unauth.yaml
- https://www.tenable.com/plugins/nessus/45434
- https://nvd.nist.gov/vuln/detail/CVE-2022-24706
- https://docs.couchdb.org/en/stable/cve/2017-12635.html
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/Apache_CouchDB_Unauth.json
- https://www.sentinelone.com/vulnerability-database/cve-2022-24706/
- https://www.exploit-db.com/exploits/44913
- https://nvd.nist.gov/vuln/detail/CVE-2018-17188
- https://s4e.io/tools/apache-couchdb-unauthenticated-access-scanner
- https://www.acunetix.com/vulnerabilities/web/couchdb-rest-api-publicly-accessible/
- https://vulners.com/nessus/COUCHDB_ADMIN_ACCESS.NASL
