---
title: 'victoriametrics-vmagent-api-exposure: VictoriaMetrics vmagent - Unauthenticated Targets Exposure'
cve: ''
severity: 低危
type: ''
vendor: victoriametrics
product: vmagent
published: '2026-09-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/victoriametrics-vmagent-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/dllrlVbJoNuTWaBXsoNX73ztveQ2TvJPEaoychbmQ8B75it5HtqPxLMIRTUO1U4qPxl9doPn0qMmiaADTSmlAcLeLazva8ik2HMXz2YVIAtLxA-KV1XMg9xUWV4v82hlkoYn
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/victoriametrics-vmagent-api-exposure.yaml
---

# victoriametrics-vmagent-api-exposure: VictoriaMetrics vmagent - Unauthenticated Targets Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dllrlVbJoNuTWaBXsoNX73ztveQ2TvJPEaoychbmQ8B75it5HtqPxLMIRTUO1U4qPxl9doPn0qMmiaADTSmlAcLeLazva8ik2HMXz2YVIAtLxA-KV1XMg9xUWV4v82hlkoYn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：vmagent
- **收录日期**：2026-09-01
- **PoC 状态**：Public

## 描述

VictoriaMetrics vmagent targets endpoint is exposed without authentication, leaking internal service inventory and scrape configuration.

## PoC

```yaml
id: victoriametrics-vmagent-api-exposure

info:
  name: VictoriaMetrics vmagent - Unauthenticated Targets Exposure
  author: RootKaito
  severity: low
  description: |
    VictoriaMetrics vmagent targets endpoint is exposed without authentication, leaking internal service inventory and scrape configuration.
  reference:
    - https://docs.victoriametrics.com/victoriametrics/vmagent/
  classification:
    cpe: cpe:2.3:a:victoriametrics:victoriametrics:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: victoriametrics
    product: vmagent
  tags: exposure,victoriametrics,vmagent,unauth,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v1/targets"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"activeTargets"'

      - type: word
        part: header
        words:
          - "X-Server-Hostname"

      - type: status
        status:
          - 200

    extractors:
      - type: json
        name: active_targets
        json:
          - ".data.activeTargets"
# digest: 4a0a0047304502210098d6ff43da04dcfcfa78252fa9b1eb67cb2b34b642af4faa1ecd80c523035519022010642aae753734ccffce04aa4094e7a59dffbc408b2b02ebb17b06970227928e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_victoriametrics-vmagent-api-exposure-victoriametrics-vmagent-unauthenticated-targets-expos.yaml`](../../pocs/2026/2026_victoriametrics-vmagent-api-exposure-victoriametrics-vmagent-unauthenticated-targets-expos.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/victoriametrics-vmagent-api-exposure.yaml
