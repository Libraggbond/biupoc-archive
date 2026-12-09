---
title: 'unauth-zwave-mqtt: Unauthenticated ZWave To MQTT Console'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ZWave To MQTT Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-zwave-mqtt.yaml
biupoc_url: https://poc.biu.life/ti/r01nA8Ev2UCIekpU-kKXRM3f-Xf6SDNF1B4UMEUkp3h9KF7eDUhJM1U2t7mseLJwhAH4oqQjUDypfec0mT5ZaF-uFGh7E3XTte-A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-zwave-mqtt.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=geeknik
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.3.2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
---

# unauth-zwave-mqtt: Unauthenticated ZWave To MQTT Console

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r01nA8Ev2UCIekpU-kKXRM3f-Xf6SDNF1B4UMEUkp3h9KF7eDUhJM1U2t7mseLJwhAH4oqQjUDypfec0mT5ZaF-uFGh7E3XTte-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ZWave To MQTT Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ZWave To MQTT Console is exposed.

## PoC

```yaml
id: unauth-zwave-mqtt

info:
  name: Unauthenticated ZWave To MQTT Console
  author: geeknik
  severity: low
  description: ZWave To MQTT Console is exposed.
  reference:
    - https://github.com/OpenZWave/Zwave2Mqtt
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"ZWave To MQTT"
  tags: misconfig,zwave,mqtt,unauth,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'ZWave To MQTT'
          - 'content="Zwavejs2Mqtt"'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c9f0c028a95bb5a0e6317b4cb90c0c3a6eb2b24351f20518fe6e51e4b7536ec50220543aa61404dbbd83b6077dc0051c8df3d043048db59c7fdda5cc1fb5e140e29d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-zwave-mqtt-unauthenticated-zwave-to-mqtt-console.yaml`](../../pocs/2025/2025_unauth-zwave-mqtt-unauthenticated-zwave-to-mqtt-console.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-zwave-mqtt.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauth-zwave-mqtt.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=geeknik
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.3.2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.2
