---
title: 'kafka-manager-unauth: Kafka Manager Panel - Unauthorized Access'
cve: ''
severity: 低危
type: ''
vendor: ''
product: kafka-manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/kafka-manager-unauth.yaml
biupoc_url: https://poc.biu.life/ti/aNR4bGk3Wuq6yJgx05cVoerqVLGgVQuAaA5BOhNpvtJT6Z_RJTHq30Lf7cwhAqwvaF9ZXdDpw57mq5LcgfmN5pkrzhF2b_o7sH5xrKU
references:
- https://s4e.io/tools/kafka-manager-panel-unauthenticated-access-scanner
- https://mygit.osfipin.com/release/36642764
- https://cn-sec.com/archives/1325701.html
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
---

# kafka-manager-unauth: Kafka Manager Panel - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aNR4bGk3Wuq6yJgx05cVoerqVLGgVQuAaA5BOhNpvtJT6Z_RJTHq30Lf7cwhAqwvaF9ZXdDpw57mq5LcgfmN5pkrzhF2b_o7sH5xrKU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kafka-manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A kafka manager unauthorized access was discovered.

## PoC

```yaml
id: kafka-manager-unauth

info:
  name: Kafka Manager Panel - Unauthorized Access
  author: Paper-Pen
  severity: low
  description: A kafka manager unauthorized access was discovered.
  reference:
    - https://github.com/yahoo/CMAK
  metadata:
    max-request: 1
    fofa-query: app="Kafka-Manager"
  tags: misconfig,apache,kafka,unauth,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Kafka Manager</title>"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a6dd8c48405627b930e6fc1c4ff06772ffc89fe9e75e105918b4eaef6a5bee7b022100f870e77d3154316c3d714d4d4342da2c071d62b5c92345f881271bb8ac5effa7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kafka-manager-unauth-kafka-manager-panel-unauthorized-access.yaml`](../../pocs/2025/2025_kafka-manager-unauth-kafka-manager-panel-unauthorized-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/kafka-manager-unauth.yaml
- https://s4e.io/tools/kafka-manager-panel-unauthenticated-access-scanner
- https://mygit.osfipin.com/release/36642764
- https://cn-sec.com/archives/1325701.html
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/apache-kafka-unauthorized-access-vulnerability/
