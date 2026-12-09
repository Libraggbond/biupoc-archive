---
title: 'robomongo-credential: RoboMongo Credential - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RoboMongo Credential
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/robomongo-credential.yaml
biupoc_url: https://poc.biu.life/ti/TXBJI1N__RcdvcNMjnlL1sdXtgzuZpOJ2kQAWJI6gxC8TUXrRLT3MkK3b87s-dJzjakyGQFQHb3Di2dPgwHebYtl
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/robomongo-credential.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://www.alibabacloud.com/help/en/security-center/developer-reference/api-sas-2018-12-03-describeimagesensitivefilelist
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.1
---

# robomongo-credential: RoboMongo Credential - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TXBJI1N__RcdvcNMjnlL1sdXtgzuZpOJ2kQAWJI6gxC8TUXrRLT3MkK3b87s-dJzjakyGQFQHb3Di2dPgwHebYtl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RoboMongo Credential
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A MongoDB credentials file used by RoboMongo was detected.

## PoC

```yaml
id: robomongo-credential

info:
  name: RoboMongo Credential - Exposure
  author: geeknik
  severity: high
  description: |
    A MongoDB credentials file used by RoboMongo was detected.
  reference:
    - https://robomongo.org/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: mongodb,robomongo,disclosure,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/db/robomongo.json"
      - "{{BaseURL}}/robomongo.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "databaseName"
          - "userName"
          - "userPassword"
          - "serverHost"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022061597fab8c62afb0ed224f1e326f4cfa6db8b83a2271a484f070ac4c1bdd6abf022100ff888746de8cf6ff32836a7173ac667cccd40cbdd78977b95687eb6cbd9c27dd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_robomongo-credential-robomongo-credential-exposure.yaml`](../../pocs/2025/2025_robomongo-credential-robomongo-credential-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/robomongo-credential.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/robomongo-credential.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/all.txt
- https://www.alibabacloud.com/help/en/security-center/developer-reference/api-sas-2018-12-03-describeimagesensitivefilelist
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.1
