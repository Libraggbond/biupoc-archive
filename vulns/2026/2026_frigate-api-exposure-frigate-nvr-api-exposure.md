---
title: 'frigate-api-exposure: Frigate NVR - API Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Frigate NVR
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/frigate-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/xuUB43tIkwUFMWU6gGj_VnJRZ6eMHYvFtXd4ewdfGqH4EzC_xmo1wfYaDmAB0rfk3rhuVKkn5dZR3nNbUZg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/frigate-api-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/frigate-nvr-api-exposure_28592
- https://cloud.projectdiscovery.io/?template=frigate-api-exposure
- https://s4e.io/tools/frigate-nvr-api-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.frigate.video/integrations/api/frigate-http-api/
---

# frigate-api-exposure: Frigate NVR - API Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xuUB43tIkwUFMWU6gGj_VnJRZ6eMHYvFtXd4ewdfGqH4EzC_xmo1wfYaDmAB0rfk3rhuVKkn5dZR3nNbUZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Frigate NVR
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected an exposed Frigate NVR API, potentially allowing unauthorized access to camera feeds, internal network configuration, and MQTT credentials.

## PoC

```yaml
id: frigate-api-exposure

info:
  name: Frigate NVR - API Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected an exposed Frigate NVR API, potentially allowing unauthorized access to camera feeds, internal network configuration, and MQTT credentials.
  reference:
    - https://frigate.video/
    - https://github.com/blakeblackshear/frigate
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Frigate"
    fofa-query: title="Frigate"
  tags: frigate,nvr,iot,exposure,camera,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/config"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "\"cameras\"", "\"version\"", "\"detectors\"")'
          - 'contains_any(body, "\"mqtt\"", "\"frigate\"", "\"birdseye\"", "\"record\"")'
        condition: and
# digest: 4a0a0047304502207c1cc1a506f3416a7937b816677aaa7a00efc1ace5113e098609321f292bbab80221009c389123b55a21ebb5637832ef5424bbd6c6604e45992ec21d505a34c14e0eb9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_frigate-api-exposure-frigate-nvr-api-exposure.yaml`](../../pocs/2026/2026_frigate-api-exposure-frigate-nvr-api-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/frigate-api-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/frigate-nvr-api-exposure_28592
- https://cloud.projectdiscovery.io/?template=frigate-api-exposure
- https://s4e.io/tools/frigate-nvr-api-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.frigate.video/integrations/api/frigate-http-api/
