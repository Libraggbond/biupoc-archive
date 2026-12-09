---
title: 'solr-admin-query: Solr - Admin Page Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Solr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/solr-query-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/MuDt9kXQti39-BhGhB5qUkGQlv6JWo5nfLll0F6tx3jB6c53FK66t9bZm3b7fmhNcG7WoN04s2KklHFqX_c
references:
- https://solr.apache.org/guide/solr/latest/getting-started/solr-admin-ui.html
- https://solr.apache.org/guide/solr/latest/query-guide/query-screen.html
- https://www.jeffgeerling.com/blog/2013/restrict-access-apache-solr/
- https://stackoverflow.com/questions/33750045/how-can-i-secure-solr-5-3-1-only-admin-pages
- https://solr.apache.org/guide/solr/latest/deployment-guide/authentication-and-authorization-plugins.html
- https://www.acunetix.com/vulnerabilities/web/apache-solr-service-exposed/
- https://nvd.nist.gov/vuln/detail/CVE-2023-50291
- https://solr.apache.org/security.html
- https://doc.sitecore.com/xp/en/developers/104/platform-administration-and-architecture/protecting-solr-over-http.html
- https://docs.alfresco.com/search-services/latest/config/security/
---

# solr-admin-query: Solr - Admin Page Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MuDt9kXQti39-BhGhB5qUkGQlv6JWo5nfLll0F6tx3jB6c53FK66t9bZm3b7fmhNcG7WoN04s2KklHFqX_c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Solr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Solr's admin page was able to be accessed with no authentication requirements in place.

## PoC

```yaml
id: solr-admin-query

info:
  name: Solr - Admin Page Access
  author: dhiyaneshDK
  severity: high
  description: Solr's admin page was able to be accessed with no authentication requirements in place.
  reference:
    - https://www.exploit-db.com/ghdb/5856
  classification:
    cpe: cpe:2.3:a:apache:solr:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: apache
    product: solr
  tags: solr,unauth,edb,misconfig,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/admin/'
      - '{{BaseURL}}/solr/admin/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Solr admin page</title>'

      - type: status
        status:
          - 200
# digest: 490a004630440220044eaa1ac1ef40b6e7d10bc31c5fd786e5991657d13730e7a0a1885860beba5a0220392437c3bb1f2ad646c8251f4f94c5b5bf354345ea1bd33c00ee9a8755b9fd80:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_solr-admin-query-solr-admin-page-access.yaml`](../../pocs/2025/2025_solr-admin-query-solr-admin-page-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/solr-query-dashboard.yaml
- https://solr.apache.org/guide/solr/latest/getting-started/solr-admin-ui.html
- https://solr.apache.org/guide/solr/latest/query-guide/query-screen.html
- https://www.jeffgeerling.com/blog/2013/restrict-access-apache-solr/
- https://stackoverflow.com/questions/33750045/how-can-i-secure-solr-5-3-1-only-admin-pages
- https://solr.apache.org/guide/solr/latest/deployment-guide/authentication-and-authorization-plugins.html
- https://www.acunetix.com/vulnerabilities/web/apache-solr-service-exposed/
- https://nvd.nist.gov/vuln/detail/CVE-2023-50291
- https://solr.apache.org/security.html
- https://doc.sitecore.com/xp/en/developers/104/platform-administration-and-architecture/protecting-solr-over-http.html
- https://docs.alfresco.com/search-services/latest/config/security/
