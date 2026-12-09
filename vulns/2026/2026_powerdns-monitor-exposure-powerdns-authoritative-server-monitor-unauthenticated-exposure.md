---
title: 'powerdns-monitor-exposure: PowerDNS Authoritative Server Monitor - Unauthenticated Exposure'
cve: ''
severity: 中危
type: ''
vendor: powerdns
product: authoritative_server
published: '2026-09-23'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/powerdns-monitor-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ZAMXd5Z-tqo6Tbsi1XfCpInJ3Fpg20RuOQ0U9HF25BbuGTge3BoYDCNX3yKSkZ8LfJ7o7RoXfATq87Qc8T6dRGLP1viW-AdjeN2eoaDOiBlqz9Scu7P0NkxFzQRVa6aZAKYTigwQCA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/powerdns-monitor-exposure.yaml
---

# powerdns-monitor-exposure: PowerDNS Authoritative Server Monitor - Unauthenticated Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZAMXd5Z-tqo6Tbsi1XfCpInJ3Fpg20RuOQ0U9HF25BbuGTge3BoYDCNX3yKSkZ8LfJ7o7RoXfATq87Qc8T6dRGLP1viW-AdjeN2eoaDOiBlqz9Scu7P0NkxFzQRVa6aZAKYTigwQCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：authoritative_server
- **收录日期**：2026-09-23
- **PoC 状态**：Public

## 描述

Exposed PowerDNS Authoritative Server monitor allows unauthenticated access to operational stats, aiding reconnaissance but not zone takeover.

## PoC

```yaml
id: powerdns-monitor-exposure

info:
  name: PowerDNS Authoritative Server Monitor - Unauthenticated Exposure
  author: ritikchaddha
  severity: medium
  description: |
    Exposed PowerDNS Authoritative Server monitor allows unauthenticated access to operational stats, aiding reconnaissance but not zone takeover.
  impact: |
    Attackers can gather DNS server info (zones, queries, client IPs, version) for further attacks, but can't modify zones without API key.
  remediation: |
    Restrict monitor to localhost, use webserver-allow-from, webserver-password, or firewall to block port 8081.
  reference:
    - https://docs.powerdns.com/authoritative/http-api/index.html
    - https://doc.powerdns.com/md/common/logging/
    - https://www.powerdns.com/powerdns-authoritative-server
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    vendor: powerdns
    product: authoritative_server
    shodan-query:
      - http.title:"PowerDNS Authoritative Server Monitor"
      - html:"PowerDNS Authoritative Server Monitor"
    fofa-query:
      - title="PowerDNS Authoritative Server Monitor"
      - body="PowerDNS Authoritative Server Monitor"
  tags: exposure,misconfig,powerdns,dns,monitor,unauth,panel

http:
  - method: GET
    path:
      - "{{BaseURL}}/"
      - "{{BaseURL}}/index.html"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "PowerDNS Authoritative Server Monitor"
          - "PowerDNS"
        condition: or

      - type: word
        part: body
        words:
          - "Queries/second"
          - "Remote server IP addresses"
          - "Log Messages"
          - "Variables"
          - "Cache hitrate"
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: version
        part: body
        group: 1
        regex:
          - '(?i)PowerDNS\s+([0-9]+\.[0-9]+(?:\.[0-9]+)?)'
          - '(?i)Authoritative Server\s+([0-9]+\.[0-9]+(?:\.[0-9]+)?)'
# digest: 4b0a00483046022100bea430449deeff011f3e308c38c8a7efad6abe7869f8475486b8cd748b8b95fd022100eee9ecc2b98a77133d87a412d78780af29fface30af3101cb750007b204eaa92:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_powerdns-monitor-exposure-powerdns-authoritative-server-monitor-unauthenticated-exposure.yaml`](../../pocs/2026/2026_powerdns-monitor-exposure-powerdns-authoritative-server-monitor-unauthenticated-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/powerdns-monitor-exposure.yaml
