---
title: 'phpmyadmin-misconfiguration: phpmyadmin Data Exposure'
cve: ''
severity: 中危
type: ''
vendor: phpmyadmin
product: phpmyadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-misconfiguration.yaml
biupoc_url: https://poc.biu.life/ti/GIkojXVJEO2zO5UMH7tM0GVfd-SQszQokCoKFS44c8qU8euy3gyRlV69E-zkXgCllsBYBY5_aD0tz5I9X2CBJk-i9r623A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-misconfiguration.yaml
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://medium.com/@Alwaleed9/from-a-misconfigured-phpmyadmin-to-full-system-access-via-rdp-in-a-simulated-environment-96f6ed8bd120
- https://www.acunetix.com/vulnerabilities/web/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-19968/
- https://www.sentinelone.com/vulnerability-database/cve-2022-0813/
- https://valencynetworks.com/kb/how-to-protect-from-phpmyadmin-exposure-attack.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-19968
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-6627
- https://blog.securelayer7.net/vulnerability-analysis-of-phpmyadmin-remote-code-execution/
- https://www.phpmyadmin.net/security/PMASA-2018-6/
---

# phpmyadmin-misconfiguration: phpmyadmin Data Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GIkojXVJEO2zO5UMH7tM0GVfd-SQszQokCoKFS44c8qU8euy3gyRlV69E-zkXgCllsBYBY5_aD0tz5I9X2CBJk-i9r623A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：phpmyadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An unauthenticated instance of phpmyadmin was discovered, which could be leveraged to access sensitive information.

## PoC

```yaml
id: phpmyadmin-misconfiguration

info:
  name: phpmyadmin Data Exposure
  author: pussycat0x
  severity: medium
  description: |
    An unauthenticated instance of phpmyadmin was discovered, which could be leveraged to access sensitive information.
  reference:
    - https://www.exploit-db.com/ghdb/6997
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
    vendor: phpmyadmin
    product: phpmyadmin
    shodan-query:
      - "http.title:phpMyAdmin"
      - http.title:"phpmyadmin"
      - http.component:"phpmyadmin"
      - cpe:"cpe:2.3:a:phpmyadmin:phpmyadmin"
    fofa-query:
      - body="pma_servername" && body="4.8.4"
      - title="phpmyadmin"
  tags: phpmyadmin,misconfig,edb,vuln


flow: http(1) || http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}/phpmyadmin/index.php?db=information_schema"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - regex("var\\s+db\\s*=\\s*\'information_schema\'",body)
          - regex("var\\s+opendb_url\\s*=\\s*\'db_structure\\.php\'",body)
        condition: and

      - type: dsl
        dsl:
          - 'contains(body, "name=\\\"login_form\\\"")'
          - 'contains(body, "id=\\\"input_username\\\"")'
        condition: and
        negative: true

  - method: GET
    path:
      - "{{BaseURL}}/phpMyAdmin/index.php?db=information_schema"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - regex("var\\s+db\\s*=\\s*\'information_schema\'",body)
          - regex("var\\s+opendb_url\\s*=\\s*\'db_structure\\.php\'",body)
        condition: and

      - type: dsl
        dsl:
          - 'contains(body, "name=\\\"login_form\\\"")'
          - 'contains(body, "id=\\\"input_username\\\"")'
        condition: and
        negative: true
# digest: 4b0a00483046022100f1b53a63b45f6e0473ce88215881b49f1f273298342c6024cc23126a476790020221009cec4671a15d248a4d9ec7028761b38a8c23336b9d7e23a170d27b62fbef56bd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpmyadmin-misconfiguration-phpmyadmin-data-exposure.yaml`](../../pocs/2025/2025_phpmyadmin-misconfiguration-phpmyadmin-data-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-misconfiguration.yaml
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://medium.com/@Alwaleed9/from-a-misconfigured-phpmyadmin-to-full-system-access-via-rdp-in-a-simulated-environment-96f6ed8bd120
- https://www.acunetix.com/vulnerabilities/web/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-19968/
- https://www.sentinelone.com/vulnerability-database/cve-2022-0813/
- https://valencynetworks.com/kb/how-to-protect-from-phpmyadmin-exposure-attack.html
- https://nvd.nist.gov/vuln/detail/CVE-2018-19968
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-6627
- https://blog.securelayer7.net/vulnerability-analysis-of-phpmyadmin-remote-code-execution/
- https://www.phpmyadmin.net/security/PMASA-2018-6/
