---
title: 'parameters-config: Parameters.yml - File Discovery'
cve: ''
severity: 高危
type: ''
vendor: ''
product: parameters-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/parameters-config.yaml
biupoc_url: https://poc.biu.life/ti/bn1Mfft3WgBw8yMEo7ImXh4vhoebp6Ri03O9FIgoRz9JYikfhPAiBJUnKKG3rp2As7jfWDKRgDJM5cxXhISqB2WEKA
references:
- https://pentest-tools.com/vulnerabilities-exploits/parametersyml-file-discovery_25852
- https://www.akto.io/test/dockercompose-yml-exposure
- https://gist.github.com/nullenc0de/12f51527f7e416f2dea529f749d53efb
- https://gist.github.com/nullenc0de/fb83110ec802f3e5e433687d6560538c
- https://www.akto.io/test/sensitive-configuration-files-listing
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://www.akto.io/test/config-file-exposure
- https://www.akto.io/test/apache-config-file-disclosure
---

# parameters-config: Parameters.yml - File Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bn1Mfft3WgBw8yMEo7ImXh4vhoebp6Ri03O9FIgoRz9JYikfhPAiBJUnKKG3rp2As7jfWDKRgDJM5cxXhISqB2WEKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：parameters-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Parameters.yml was discovered.

## PoC

```yaml
id: parameters-config

info:
  name: Parameters.yml - File Discovery
  author: DhiyaneshDK
  severity: high
  description: Parameters.yml was discovered.
  reference:
    - https://www.exploit-db.com/ghdb/5986
  metadata:
    verified: true
    max-request: 4
    shodan-query: html:"parameters.yml"
  tags: exposure,cloud,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/parameters.yml"
      - "{{BaseURL}}/app/config/parameters.yml"
      - "{{BaseURL}}/parameters.yml.dist"
      - "{{BaseURL}}/app/config/parameters.yml.dist"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'parameters:'
          - 'database_user'
          - 'database_password'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100aa580c5c6bb749a449210584d12c7a959a8625df30f232f228995f026033d45a022100e787080e7f62557ca1160d186f15e76eaef5e42de4958dfa42228ed1d23bcba0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_parameters-config-parameters-yml-file-discovery.yaml`](../../pocs/2025/2025_parameters-config-parameters-yml-file-discovery.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/parameters-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/parametersyml-file-discovery_25852
- https://www.akto.io/test/dockercompose-yml-exposure
- https://gist.github.com/nullenc0de/12f51527f7e416f2dea529f749d53efb
- https://gist.github.com/nullenc0de/fb83110ec802f3e5e433687d6560538c
- https://www.akto.io/test/sensitive-configuration-files-listing
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://www.akto.io/test/config-file-exposure
- https://www.akto.io/test/apache-config-file-disclosure
