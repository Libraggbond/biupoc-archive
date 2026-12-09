---
title: 'unauth-kafka-config-editor: Kafka Config Editor - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: kafka-config-editor
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-kafka-config-editor.yaml
biupoc_url: https://poc.biu.life/ti/dAFVpDj6brqCCjNJanEeFCFSdLPjgwRR2dyb4LU1tFAXmUoem6Tw_wU1cI7NcBghW15beBJnODNMhTD10dNG0C7UHoxc_kkpMxIXD-sVzWW22k6b
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/unauth-kafka-config-editor.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
---

# unauth-kafka-config-editor: Kafka Config Editor - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dAFVpDj6brqCCjNJanEeFCFSdLPjgwRR2dyb4LU1tFAXmUoem6Tw_wU1cI7NcBghW15beBJnODNMhTD10dNG0C7UHoxc_kkpMxIXD-sVzWW22k6b) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kafka-config-editor
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Kafka Config Editor was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-kafka-config-editor

info:
  name: Kafka Config Editor - Unauthenticated Access
  author: DhiyaneshDk
  severity: high
  description: |
    Kafka Config Editor was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: kafka,misconfig,unauth,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "Config Editor", "Current Config", "Update Config")'
          - 'status_code == 200'
        condition: and
# digest: 490a00463044022029994504b73a28c3d0a7813daf21a1dd7e80b7353d7920d869cb807f9bd5e15702203e6cee5cdc4fce5353f625215a739d9acd49ed36ff377388ae54a22fc6916f5e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-kafka-config-editor-kafka-config-editor-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-kafka-config-editor-kafka-config-editor-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-kafka-config-editor.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/unauth-kafka-config-editor.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
