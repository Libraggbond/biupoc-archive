---
title: 'exposed-nomad: Nomad - Exposed Jobs'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Nomad
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nomad-jobs.yaml
biupoc_url: https://poc.biu.life/ti/ACcImF_suM5_QUpvM0Sz0b3SIYkM_qEPp8z0YRXLBTJe80pgsyHRprOJVaOWiaPa4xTucQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nomad-jobs.yaml
---

# exposed-nomad: Nomad - Exposed Jobs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ACcImF_suM5_QUpvM0Sz0b3SIYkM_qEPp8z0YRXLBTJe80pgsyHRprOJVaOWiaPa4xTucQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Nomad
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Nomad jobs were discovered.

## PoC

```yaml
id: exposed-nomad

info:
  name: Nomad - Exposed Jobs
  author: pdteam
  severity: medium
  description: Nomad jobs were discovered.
  reference:
    - https://www.nomadproject.io/docs/internals/security
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: nomad,devops,hashicorp,panel,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ui/jobs"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Nomad"
          - "nomad-ui"
        condition: and

      - type: word
        words:
          - "text/html"
        part: header

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bdafa8336d85e71f4e41f1c82c36fa4fb8013eb03c7c00ec45e668a54d5c706f02207062f38409b71d592e52cb69cdda40541579870a7b675947bd493a893a430a64:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-nomad-nomad-exposed-jobs.yaml`](../../pocs/2025/2025_exposed-nomad-nomad-exposed-jobs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nomad-jobs.yaml
