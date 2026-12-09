---
title: 'nessie-unauth: Project Nessie - Unauthenticated API Access'
cve: ''
severity: 高危
type: ''
vendor: projectnessie
product: nessie
published: '2026-11-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nessie-unauth.yaml
biupoc_url: https://poc.biu.life/ti/z27rEN9JT88eL5eVl6vKtreI-KDbxwDbzHxXrKCVnku3bg97gVv4y3vhHy9YxveAKQRTfMWrf0j7jBBsXDroKp54OGAkZna45NA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nessie-unauth.yaml
---

# nessie-unauth: Project Nessie - Unauthenticated API Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z27rEN9JT88eL5eVl6vKtreI-KDbxwDbzHxXrKCVnku3bg97gVv4y3vhHy9YxveAKQRTfMWrf0j7jBBsXDroKp54OGAkZna45NA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nessie
- **收录日期**：2026-11-16
- **PoC 状态**：Public

## 描述

Project Nessie ships with nessie.server.authentication.enabled=false by default, so every request to the Nessie REST API is served as anonymous. An unauthenticated GET /api/v2/trees returns all branches and tags with their commit hashes, and the same access allows creating commits, merging, reassigning and deleting references of the data lakehouse catalog.

## PoC

```yaml
id: nessie-unauth

info:
  name: Project Nessie - Unauthenticated API Access
  author: s4e-io
  severity: high
  description: |
    Project Nessie ships with nessie.server.authentication.enabled=false by default, so every request to the Nessie REST API is served as anonymous. An unauthenticated GET /api/v2/trees returns all branches and tags with their commit hashes, and the same access allows creating commits, merging, reassigning and deleting references of the data lakehouse catalog.
  remediation: |
    Set nessie.server.authentication.enabled=true with a valid OIDC configuration, enable authorization rules, and restrict network access to the Nessie server.
  reference:
    - https://projectnessie.org/nessie-latest/authentication/
    - https://github.com/projectnessie/nessie/blob/nessie-0.110.0/servers/quarkus-server/src/main/resources/application.properties
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:N
    cvss-score: 8.2
    cwe-id: CWE-306
  metadata:
    verified: true
    vendor: projectnessie
    product: nessie
    shodan-query: http.title:"Nessie"
  tags: nessie,iceberg,exposure,misconfig,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v2/trees"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"references"'
          - '"hasMore"'
        condition: and

      - type: regex
        part: body
        regex:
          - '"type"\s*:\s*"(BRANCH|TAG)"'

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200

    extractors:
      - type: json
        part: body
        json:
          - '.references[].name'
# digest: 4a0a0047304502210096c77f27efd537ac0d13d77462cf71d98595cfd75df81553de38bae515b6b3b9022003e93e0e51f648d610ccfd7a6b347ad36c73f046e3560cdd4277248c18d30e7b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_nessie-unauth-project-nessie-unauthenticated-api-access.yaml`](../../pocs/2026/2026_nessie-unauth-project-nessie-unauthenticated-api-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nessie-unauth.yaml
