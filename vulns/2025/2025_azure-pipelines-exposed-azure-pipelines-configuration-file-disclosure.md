---
title: 'azure-pipelines-exposed: Azure Pipelines Configuration File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-pipelines
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/azure-pipelines-exposed.yaml
biupoc_url: https://poc.biu.life/ti/XgN30iT5spEsoZlK96ZLZw5_fFM1hJVrZPCKTOY4tvP-Hiu8G1lyV1tzUoz30v-bDnVQX6u1nlbE-l7MMZnPpnnWp6QHEMn93n0vApVQAVTq1xQv
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/azure-pipelines-exposed.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://github.com/projectdiscovery/nuclei-templates
---

# azure-pipelines-exposed: Azure Pipelines Configuration File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XgN30iT5spEsoZlK96ZLZw5_fFM1hJVrZPCKTOY4tvP-Hiu8G1lyV1tzUoz30v-bDnVQX6u1nlbE-l7MMZnPpnnWp6QHEMn93n0vApVQAVTq1xQv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-pipelines
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Azure Pipelines internal critical file is disclosed.

## PoC

```yaml
id: azure-pipelines-exposed

info:
  name: Azure Pipelines Configuration File Disclosure
  author: DhiyaneshDk
  severity: medium
  description: Azure Pipelines internal critical file is disclosed.
  classification:
    cpe: cpe:2.3:a:microsoft:azure_pipelines_agent:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: microsoft
    product: azure_pipelines_agent
    shodan-query: html:"azure-pipelines.yml"
  tags: config,exposure,azure,microsoft,cloud,devops,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.azure-pipelines.yml"
      - "{{BaseURL}}/azure-pipelines.yml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "trigger:"
          - "pool:"
          - "variables:"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a00463044021f2d5f028b74f4258603b7d9285fac5aa9cc594a7d5023c6b13e9fc152f927e40221008633c849d87c9dab0448899c1d6d00e251da5f42d87c28aae678015ad5de7c41:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-pipelines-exposed-azure-pipelines-configuration-file-disclosure.yaml`](../../pocs/2025/2025_azure-pipelines-exposed-azure-pipelines-configuration-file-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/azure-pipelines-exposed.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.0.7
- https://github.com/projectdiscovery/nuclei-templates
