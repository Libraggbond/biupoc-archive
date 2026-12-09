---
title: 'exposed-kafdrop: Publicly exposed Kafdrop Interface'
cve: ''
severity: 低危
type: ''
vendor: ''
product: kafdrop
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kafdrop.yaml
biupoc_url: https://poc.biu.life/ti/Sj9Q2Ve9btJHLz7Hef170QchgpHlwOpJuq4H1m8au1GM06bvDdQUODmfyIEQ_bppj1IN8LerPvUTLFEJ8ILIIQF7
references:
- https://spectralops.io/blog/misconfigured-kafdrop-puts-companies-apache-kafka-completely-exposed/
- https://heimdalsecurity.com/blog/misconfigured-kafdrop-instances-lead-to-sensitive-data-exposure-for-various-big-companies/
- https://www.helpnetsecurity.com/2021/12/06/kafdrop-flaw/
- https://github.com/obsidiandynamics/kafdrop
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/misconfiguration/exposed-kafdrop.yaml
- https://kafdrop.com/
- https://www.baeldung.com/ops/apache-kafka-kafdrop-web-ui
- https://www.bankinfosecurity.com/kafdrop-flaw-risks-data-major-global-players-a-18067
---

# exposed-kafdrop: Publicly exposed Kafdrop Interface

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sj9Q2Ve9btJHLz7Hef170QchgpHlwOpJuq4H1m8au1GM06bvDdQUODmfyIEQ_bppj1IN8LerPvUTLFEJ8ILIIQF7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kafdrop
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Publicly Kafdrop Interface is exposed.

## PoC

```yaml
id: exposed-kafdrop

info:
  name: Publicly exposed Kafdrop Interface
  author: dhiyaneshDk
  severity: low
  description: Publicly Kafdrop Interface is exposed.
  metadata:
    max-request: 1
  tags: exposure,misconfig,kafdrop,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers:
      - type: word
        words:
          - "<title>Kafdrop: Broker List</title>"
          - "Kafka Cluster Overview"
        condition: and
# digest: 4a0a00473045022100c6791fec8cc7cb1bac3f840a51e9ddce608c7e5701c8c397f10b195b0a906f43022001d46106181141d480f6837221cd62adb658afc38b654b02d3cad8393ae2a6b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-kafdrop-publicly-exposed-kafdrop-interface.yaml`](../../pocs/2025/2025_exposed-kafdrop-publicly-exposed-kafdrop-interface.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kafdrop.yaml
- https://spectralops.io/blog/misconfigured-kafdrop-puts-companies-apache-kafka-completely-exposed/
- https://heimdalsecurity.com/blog/misconfigured-kafdrop-instances-lead-to-sensitive-data-exposure-for-various-big-companies/
- https://www.helpnetsecurity.com/2021/12/06/kafdrop-flaw/
- https://github.com/obsidiandynamics/kafdrop
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/misconfiguration/exposed-kafdrop.yaml
- https://kafdrop.com/
- https://www.baeldung.com/ops/apache-kafka-kafdrop-web-ui
- https://www.bankinfosecurity.com/kafdrop-flaw-risks-data-major-global-players-a-18067
