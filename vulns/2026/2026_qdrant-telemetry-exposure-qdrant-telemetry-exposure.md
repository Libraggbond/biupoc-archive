---
title: 'qdrant-telemetry-exposure: Qdrant - Telemetry Exposure'
cve: ''
severity: 中危
type: ''
vendor: qdrant
product: qdrant
published: '2026-09-23'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/qdrant-telemetry-exposure.yaml
biupoc_url: https://poc.biu.life/ti/CxmXQFdtfFSppnuHsL_5BuU1pz_v95MKePduniY9oRMj0CpvYmQVZg7t-fJW1CwIwUvPUJ0DYU4jRj3kom08
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/qdrant-telemetry-exposure.yaml
---

# qdrant-telemetry-exposure: Qdrant - Telemetry Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CxmXQFdtfFSppnuHsL_5BuU1pz_v95MKePduniY9oRMj0CpvYmQVZg7t-fJW1CwIwUvPUJ0DYU4jRj3kom08) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：qdrant
- **收录日期**：2026-09-23
- **PoC 状态**：Public

## 描述

Qdrant ships with no API key configured. When service.api_key is unset, the internal /telemetry endpoint answers unauthenticated requests and returns the instance UUID, the running Qdrant version, the number of collections, the cluster configuration, and per-endpoint REST and gRPC request statistics. Reaching this endpoint without a credential also proves that no API key is enforced on the instance at all, since Qdrant gates /telemetry behind the same key as the rest of its REST API.

## PoC

```yaml
id: qdrant-telemetry-exposure

info:
  name: Qdrant - Telemetry Exposure
  author: DevamShah
  severity: medium
  description: |
    Qdrant ships with no API key configured. When service.api_key is unset, the internal /telemetry endpoint answers unauthenticated requests and returns the instance UUID, the running Qdrant version, the number of collections, the cluster configuration, and per-endpoint REST and gRPC request statistics. Reaching this endpoint without a credential also proves that no API key is enforced on the instance at all, since Qdrant gates /telemetry behind the same key as the rest of its REST API.
  impact: |
    The response discloses the exact Qdrant build for targeted exploitation, the cluster topology, and traffic patterns that reveal which collections and endpoints are in active use. Because /telemetry is unauthenticated only when service.api_key is unset, a match also confirms the data plane is reachable without credentials, allowing the embedded corpus behind a RAG application to be read, poisoned, or deleted.
  remediation: |
    Set service.api_key (and read_only_api_key where a read role is needed) so Qdrant enforces authentication on the REST and gRPC APIs, enable TLS, and keep port 6333 behind an authenticated network boundary rather than on a public interface.
  reference:
    - https://qdrant.tech/documentation/guides/security/
    - https://api.qdrant.tech/api-reference/service/telemetry
    - https://github.com/qdrant/qdrant
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    vendor: qdrant
    product: qdrant
    shodan-query: 'html:"qdrant - vector search engine"'
  tags: qdrant,vectordb,exposure,unauth,ai,misconfig

http:
  - raw:
      - |
        GET /telemetry HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"app\":{\"name\":\"qdrant\"", "\"collections\":{\"number_of_collections\"", "\"requests\":{\"rest\":", "\"status\":\"ok\"")'
          - 'contains(content_type, "application/json")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: json
        part: body
        json:
          - '.result.app.version'
          - '.result.collections.number_of_collections'
# digest: 4b0a00483046022100a963856a37b1c1932800644350111f3917d311a97699c46507bb500d17df8f760221009b8289a50781e6b152b5dfc62ac187467656079ad31e7fdae091ed13f2788930:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_qdrant-telemetry-exposure-qdrant-telemetry-exposure.yaml`](../../pocs/2026/2026_qdrant-telemetry-exposure-qdrant-telemetry-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/qdrant-telemetry-exposure.yaml
