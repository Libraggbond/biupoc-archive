---
title: 'puppetdb-dashboard-unauth: PuppetDB Dashboard - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: puppet
product: PuppetDB
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/puppetdb-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/LPbX7oVFUbFBwBsaroFPBy8upcAcNL0-3D569VpdFNwo1yK6OVlmzCm5kWTamnTNjWvRxl98PukUnqIdwc--79sAV4nkRnuK3ofC4svH2ILp
references: []
---

# puppetdb-dashboard-unauth: PuppetDB Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LPbX7oVFUbFBwBsaroFPBy8upcAcNL0-3D569VpdFNwo1yK6OVlmzCm5kWTamnTNjWvRxl98PukUnqIdwc--79sAV4nkRnuK3ofC4svH2ILp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PuppetDB
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

PuppetDB dashboard and API endpoints were found accessible without authentication. PuppetDB stores infrastructure configuration data including node facts, catalogs, and reports. Unauthenticated access exposes sensitive infrastructure details such as hostnames, IP addresses, OS versions, installed packages, Puppet classes, and configuration parameters across the entire managed environment.

## PoC

```yaml
id: puppetdb-dashboard-unauth

info:
  name: PuppetDB Dashboard - Unauthenticated Access
  author: DhiyaneshDk,pussycat0x
  severity: high
  description: |
    PuppetDB dashboard and API endpoints were found accessible without authentication. PuppetDB stores infrastructure configuration data including node facts, catalogs, and reports. Unauthenticated access exposes sensitive infrastructure details such as hostnames, IP addresses, OS versions, installed packages, Puppet classes, and configuration parameters across the entire managed environment.
  impact: |
    An attacker can enumerate the entire Puppet-managed infrastructure, extract node facts (hostnames, IPs, OS details, hardware specs), read catalogs containing configuration secrets, and gather intelligence for lateral movement or targeted attacks.
  remediation: |
    Restrict access to PuppetDB by configuring certificate-based authentication (mutual TLS) in the jetty.ini or webserver.conf. Use firewall rules to limit access to trusted Puppet infrastructure hosts only. Disable the dashboard in production or place it behind an authenticated reverse proxy.
  reference:
    - https://puppet.com/docs/puppetdb/latest/configure.html
    - https://puppet.com/docs/puppetdb/latest/api/index.html
    - https://puppet.com/security/cve/CVE-2020-7943
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-306
    cpe: cpe:2.3:a:puppet:puppetdb:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 5
    shodan-query: 'title:"PuppetDB: Dashboard"'
    fofa-query: 'title="PuppetDB: Dashboard"'
    product: puppetdb
    vendor: puppet
  tags: puppetdb,misconfig,exposure,unauth,dashboard

flow: http(1) && http(2)
http:
  - method: GET
    path:
      - "{{BaseURL}}/pdb/dashboard/index.html"
      - "{{BaseURL}}/dashboard/index.html"

    stop-at-first-match:

    matchers:
      - type: dsl
        dsl:
          - 'contains(body, "PuppetDB: Dashboard")'
          - 'contains_any(body, "metrics","population","puppetdb")'
          - 'status_code == 200'
        condition: and
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/pdb/query/v4/facts"

    matchers:
      - type: dsl
        dsl:
          - 'contains(header, "application/json")'
          - 'contains_all(body, "certname","environment","value")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a00483046022100fe0f60564f8b09b551fe3897d1fc9ba8617d6c6a59b563616b478ee8aa7eeaba022100fae1e9a44339b6171799ef34fd9c50233324c337eeeb3c4e2ff98c28361dccb1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_puppetdb-dashboard-unauth-puppetdb-dashboard-unauthenticated-access.yaml`](../../pocs/2026/2026_puppetdb-dashboard-unauth-puppetdb-dashboard-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/puppetdb-dashboard-unauth.yaml
- 无
