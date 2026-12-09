---
title: 'kafka-cruise-control: Kafka Cruise Control UI'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Kafka Cruise Control
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kafka-cruise-control.yaml
biupoc_url: https://poc.biu.life/ti/a8ouaHWsE_eF5g0QfirrkHsifPZuG5wIkkJldIvX7hZaAzqJtGV2RVh-iiIGUk4xNDHY6CFHALdrG1M
references:
- https://github.com/linkedin/cruise-control-ui
- https://github.com/linkedin/cruise-control
- https://strimzi.io/blog/2023/01/11/hacking-for-cruise-control-ui/
- https://www.linkedin.com/blog/engineering/open-source/introducing-kafka-cruise-control-frontend
- https://docs.aws.amazon.com/msk/latest/developerguide/cruise-control.html
- https://medium.com/teads-engineering/visualization-in-kafka-cruise-control-83da2e0a93e3
- https://cefboud.com/posts/kafka-cruise-control/
- https://www.freecodecamp.org/news/stop-managing-kafka-manually-a-guide-to-kafka-ui-and-cruise-control/
---

# kafka-cruise-control: Kafka Cruise Control UI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a8ouaHWsE_eF5g0QfirrkHsifPZuG5wIkkJldIvX7hZaAzqJtGV2RVh-iiIGUk4xNDHY6CFHALdrG1M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kafka Cruise Control
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kafka Cruise Control UI is exposed.

## PoC

```yaml
id: kafka-cruise-control

info:
  name: Kafka Cruise Control UI
  author: dhiyaneshDK
  severity: medium
  description: Kafka Cruise Control UI is exposed.
  metadata:
    max-request: 1
    shodan-query: http.title:"Kafka Cruise Control UI"
  tags: kafka,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: word
        words:
          - '<title>Kafka Cruise Control UI</title>'
# digest: 4a0a0047304502210097574194c530739255e891ccf560ca3e0cead18102e53a7f7c250ab0d75328c002200b18f0b043efe7af501b6b44938ba051ab559a0bbf70c589ff484c330fced6fd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kafka-cruise-control-kafka-cruise-control-ui.yaml`](../../pocs/2025/2025_kafka-cruise-control-kafka-cruise-control-ui.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kafka-cruise-control.yaml
- https://github.com/linkedin/cruise-control-ui
- https://github.com/linkedin/cruise-control
- https://strimzi.io/blog/2023/01/11/hacking-for-cruise-control-ui/
- https://www.linkedin.com/blog/engineering/open-source/introducing-kafka-cruise-control-frontend
- https://docs.aws.amazon.com/msk/latest/developerguide/cruise-control.html
- https://medium.com/teads-engineering/visualization-in-kafka-cruise-control-83da2e0a93e3
- https://cefboud.com/posts/kafka-cruise-control/
- https://www.freecodecamp.org/news/stop-managing-kafka-manually-a-guide-to-kafka-ui-and-cruise-control/
