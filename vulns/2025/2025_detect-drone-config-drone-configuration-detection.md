---
title: 'detect-drone-config: Drone - Configuration Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Drone
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/detect-drone-config.yaml
biupoc_url: https://poc.biu.life/ti/ZqGQ3e7Kw0Gq7JlTuUhZ33H-Zqu_YUnkR24grgjISPMt52aU5vfWfmgqsGJJDTZiEFie6qvEvcA81F-AxiPoW1Dz
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/detect-drone-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/detect-drone.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# detect-drone-config: Drone - Configuration Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZqGQ3e7Kw0Gq7JlTuUhZ33H-Zqu_YUnkR24grgjISPMt52aU5vfWfmgqsGJJDTZiEFie6qvEvcA81F-AxiPoW1Dz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Drone
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Drone CI configuration file was discovered. The exposed file can disclose pipeline definitions, container images and references to secrets.

## PoC

```yaml
id: detect-drone-config

info:
  name: Drone - Configuration Detection
  author: geeknik,FLX
  severity: high
  description: |
    Drone CI configuration file was discovered. The exposed file can disclose pipeline definitions, container images and references to secrets.
  reference:
    - https://github.com/drone/drone
    - https://docs.drone.io/pipeline/configuration/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,drone,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/.drone.yml"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '(?m)^kind:[ \t]*pipeline\s*$'
          - '(?m)^steps:\s*$'
          - '(?m)^[ \t]+(image|commands|settings|environment):'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a004630440220487ab449736a52d60334d81fead692f29d2619f9161cdd16405c19e6b4b7022a02200fb17f9faab99b7f3c8a6f5c6103e5774b1c1222f9763dd645a3e55083555d1f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_detect-drone-config-drone-configuration-detection.yaml`](../../pocs/2025/2025_detect-drone-config-drone-configuration-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/detect-drone-config.yaml
- https://github.com/geeknik/the-nuclei-templates/blob/main/detect-drone.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
