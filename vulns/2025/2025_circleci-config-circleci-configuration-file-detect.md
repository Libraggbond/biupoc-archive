---
title: 'circleci-config: CircleCI Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CircleCI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/circleci-config.yaml
biupoc_url: https://poc.biu.life/ti/-wsWI4b3TMJkJxj-tXB_QZDbmzMpjev_smAp_snwRsdPp_18U4xdZQj3RQ7xEpCY9Y8h8PLsAvAgoIPsd9M0rEQmhliTxw
references:
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/circleci-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/circleci-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.5
- https://circleci.com/docs/reference/configuration-reference/
- https://circleci.com/docs/guides/getting-started/config-intro/
---

# circleci-config: CircleCI Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-wsWI4b3TMJkJxj-tXB_QZDbmzMpjev_smAp_snwRsdPp_18U4xdZQj3RQ7xEpCY9Y8h8PLsAvAgoIPsd9M0rEQmhliTxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CircleCI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CircleCI config.yml file was detected.

## PoC

```yaml
id: circleci-config

info:
  name: CircleCI Configuration File - Detect
  author: geeknik
  severity: medium
  description: CircleCI config.yml file was detected.
  reference:
    - https://circleci.com/docs/2.0/sample-config/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,circleci,vuln

http:
  - method: GET
    host-redirects: true
    max-redirects: 3
    path:
      - "{{BaseURL}}/.circleci/config.yml"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'regex("^version: ", body) && contains(body, "jobs:")'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bd7a680f4a30e2e45a7a5d2edddf29a6a78e8df72a82679c21d566a6b33227c70221009f1983b01b64e1dbfa43e83b9125702fd94b87e74a2ef4efde689178c2861c80:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_circleci-config-circleci-configuration-file-detect.yaml`](../../pocs/2025/2025_circleci-config-circleci-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/circleci-config.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/circleci-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/circleci-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.5
- https://circleci.com/docs/reference/configuration-reference/
- https://circleci.com/docs/guides/getting-started/config-intro/
