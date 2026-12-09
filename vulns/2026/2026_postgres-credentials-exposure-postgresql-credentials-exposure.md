---
title: 'postgres-credentials-exposure: PostgreSQL Credentials - Exposure'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/postgres-credentials-exposure.yaml
biupoc_url: https://poc.biu.life/ti/HrZk74Mk3OzMpGMa_sfOxNdWE7z3gjxhzm6RmAovvHyGdQ1UmbNaN3V0xsyzNvGp8zntBWRl5hrSl_M-MUND_FLc7T0Vmn0
references:
- https://pentest-tools.com/vulnerabilities-exploits/postgresql-credentials-exposure_28479
- https://s4e.io/tools/postgresql-credentials-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/73705502298e99e8d4d8b8b6c462f021125e66ee
- https://github.com/projectdiscovery/nuclei-templates
- https://www.reddit.com/r/PostgreSQL/comments/1cb7mqp/help_me_understand_security_of_exposed_postgres/
---

# postgres-credentials-exposure: PostgreSQL Credentials - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HrZk74Mk3OzMpGMa_sfOxNdWE7z3gjxhzm6RmAovvHyGdQ1UmbNaN3V0xsyzNvGp8zntBWRl5hrSl_M-MUND_FLc7T0Vmn0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PostgreSQL
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects the exposure of PostgreSQL credentials and history files (.pgpass) via HTTP. These files may contain plaintext database usernames and passwords, and their leakage could allow unauthorized access to sensitive databases or internal infrastructure.

## PoC

```yaml
id: postgres-credentials-exposure

info:
  name: PostgreSQL Credentials - Exposure
  author: theamanrawat
  severity: high
  description: |
    Detects the exposure of PostgreSQL credentials and history files (.pgpass) via HTTP. These files may contain plaintext database usernames and passwords, and their leakage could allow unauthorized access to sensitive databases or internal infrastructure.
  reference:
    - https://www.postgresql.org/docs/current/libpq-pgpass.html
    - https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html#postgresql
  tags: exposure,config,postgres,database,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.pgpass"

    matchers-condition: and
    matchers:
      - type: regex
        name: pgpass
        regex:
          - "([a-zA-Z0-9.-]+):5432:([a-zA-Z0-9_*-]+):([a-zA-Z0-9_-]+):(.+)"

      - type: status
        status:
          - 200
# digest: 490a0046304402204d963d942b2749cd2856f38c5f6dc5409e75daa4071041945be90c7739f11a7e022049cec8d5a518da69f96439a988602e49e03eda1adb3f4506e8c1cdc619d2926b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_postgres-credentials-exposure-postgresql-credentials-exposure.yaml`](../../pocs/2026/2026_postgres-credentials-exposure-postgresql-credentials-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/postgres-credentials-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/postgresql-credentials-exposure_28479
- https://s4e.io/tools/postgresql-credentials-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/73705502298e99e8d4d8b8b6c462f021125e66ee
- https://github.com/projectdiscovery/nuclei-templates
- https://www.reddit.com/r/PostgreSQL/comments/1cb7mqp/help_me_understand_security_of_exposed_postgres/
