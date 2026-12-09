---
title: 'apache-zeppelin-unauth: Apache Zeppelin - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: apache
product: apache-zeppelin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-zeppelin-unauth.yaml
biupoc_url: https://poc.biu.life/ti/WY6rT6yDHnOVU6RSWcunFXz_kMfNksJ90hlzPObH3LA1hYqHJWJx2lnMwXhpf2DkZMAVWw05sMnSpG-lpgPvAeZnFSNdmSOwtf0tgw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-zeppelin-unauth.yaml
- https://www.ameeba.com/blog/cve-2024-41169-unauthenticated-access-to-server-resources-via-apache-zeppelin/
- https://github.com/advisories/GHSA-7pgf-ppxw-8624
- https://security.snyk.io/package/maven/org.apache.zeppelin%3Azeppelin-server/0.11.0
- https://zeppelin.apache.org/security.html
- https://app.opencve.io/cve/?product=zeppelin&vendor=apache
---

# apache-zeppelin-unauth: Apache Zeppelin - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WY6rT6yDHnOVU6RSWcunFXz_kMfNksJ90hlzPObH3LA1hYqHJWJx2lnMwXhpf2DkZMAVWw05sMnSpG-lpgPvAeZnFSNdmSOwtf0tgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：apache-zeppelin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Zeppelin server was able to be accessed because no authentication was required.

## PoC

```yaml
id: apache-zeppelin-unauth

info:
  name: Apache Zeppelin - Unauthenticated Access
  author: j4vaovo
  severity: high
  description: |
    Apache Zeppelin server was able to be accessed because no authentication was required.
  reference:
    - https://www.adminxe.com/2172.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:L
    cvss-score: 8.6
    cwe-id: CWE-285
    cpe: cpe:2.3:a:apache:zeppelin:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Zeppelin"
    fofa-query: title="Zeppelin"
    product: zeppelin
    vendor: apache
  tags: misconfig,apache,zeppelin,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/security/ticket"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'status":"OK'
          - '"ticket":"anonymous"'
        condition: and

      - type: word
        part: header
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 490a0046304402205cf9bc3f2aec7e82e0ab041a0d507ac60a362b38f44602b11ebf0bde0fe6cd6802205a4dc72b21b798acbbc20e8678c6a4c7418252320bd23c532508dfa07e9dfadd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-zeppelin-unauth-apache-zeppelin-unauthenticated-access.yaml`](../../pocs/2025/2025_apache-zeppelin-unauth-apache-zeppelin-unauthenticated-access.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-zeppelin-unauth.yaml
- https://www.ameeba.com/blog/cve-2024-41169-unauthenticated-access-to-server-resources-via-apache-zeppelin/
- https://github.com/advisories/GHSA-7pgf-ppxw-8624
- https://security.snyk.io/package/maven/org.apache.zeppelin%3Azeppelin-server/0.11.0
- https://zeppelin.apache.org/security.html
- https://app.opencve.io/cve/?product=zeppelin&vendor=apache
