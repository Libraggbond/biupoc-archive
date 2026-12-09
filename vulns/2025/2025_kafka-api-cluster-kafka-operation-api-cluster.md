---
title: 'kafka-api-cluster: Kafka Operation API - Cluster'
cve: ''
severity: 高危
type: ''
vendor: ''
product: kafka
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kafka-api-cluster.yaml
biupoc_url: https://poc.biu.life/ti/_pP94liBhDUZ5qH8yRK3Eo4rfcl5xaIBuwfgQNZBz1hTgAsXv50v99PdSTC-l6E2Qo_Ybc3tmMyupqkz9IXgRUQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/kafka-operation-api-cluster_28226
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/adfc95383d4b9f714f8c74ac4b57b72b787cca68
- https://kafka.apache.org/42/apis/
- https://docs.confluent.io/kafka/kafka-apis.html
- https://learn.microsoft.com/en-us/rest/api/confluent/cluster/create-or-update?view=rest-confluent-2024-07-01
---

# kafka-api-cluster: Kafka Operation API - Cluster

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_pP94liBhDUZ5qH8yRK3Eo4rfcl5xaIBuwfgQNZBz1hTgAsXv50v99PdSTC-l6E2Qo_Ybc3tmMyupqkz9IXgRUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kafka
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Kafka Operation API Cluster page was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: kafka-api-cluster

info:
  name: Kafka Operation API - Cluster
  author: DhiyaneshDk
  severity: high
  description: |
    Kafka Operation API Cluster page was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: kafka,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/kafka/clusters"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "bootstrap_servers", "brokers", "version")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022052318c69589728c90d128c66ffbb309a1999e1c2e3832d99eb5f082e9a404eb3022100cfe9f2dcdc29eff4d920d384b616b4a0593d413b9dee50f07fa28a4ed95cc160:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kafka-api-cluster-kafka-operation-api-cluster.yaml`](../../pocs/2025/2025_kafka-api-cluster-kafka-operation-api-cluster.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kafka-api-cluster.yaml
- https://pentest-tools.com/vulnerabilities-exploits/kafka-operation-api-cluster_28226
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.5
- https://cve.imfht.com/poc_detail/adfc95383d4b9f714f8c74ac4b57b72b787cca68
- https://kafka.apache.org/42/apis/
- https://docs.confluent.io/kafka/kafka-apis.html
- https://learn.microsoft.com/en-us/rest/api/confluent/cluster/create-or-update?view=rest-confluent-2024-07-01
