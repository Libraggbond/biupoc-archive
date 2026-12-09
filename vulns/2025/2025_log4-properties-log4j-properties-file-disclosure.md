---
title: 'log4-properties: Log4j Properties - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Log4j
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/log4-properties.yaml
biupoc_url: https://poc.biu.life/ti/iQlu8oZsX6pwOgia37Jq3pmN29uXzzt-th5rbJWUarzkjBad8G_1709Uy0gEZXoPuxRTPrNIeGs5EObGFVbVT05C
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/log4-properties.yaml
---

# log4-properties: Log4j Properties - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iQlu8oZsX6pwOgia37Jq3pmN29uXzzt-th5rbJWUarzkjBad8G_1709Uy0gEZXoPuxRTPrNIeGs5EObGFVbVT05C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Log4j
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Log4j Properties file is exposed.

## PoC

```yaml
id: log4-properties

info:
  name: Log4j Properties - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Log4j Properties file is exposed.
  reference:
    - https://docs.oracle.com/cd/E29578_01/webhelp/cas_webcrawler/src/cwcg_config_log4j_file.html
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"log4j.properties"
  tags: exposure,files,log4j,oracle,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/log4j.properties'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'log4j.rootLogger='
          - 'log4j.logger'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a004730450220349648196fbaceea3637775795f546d8da38c825a33476bd16be2774419381bf022100889f12ed495c2fe60d69ade8515f7331343f15b6ee58a67c2937dc8be4d96447:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_log4-properties-log4j-properties-file-disclosure.yaml`](../../pocs/2025/2025_log4-properties-log4j-properties-file-disclosure.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/log4-properties.yaml
