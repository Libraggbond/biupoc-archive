---
title: 'google-adk-webui-exposed: Google ADK Development UI Exposure'
cve: ''
severity: ''
type: ''
vendor: ''
product: Google ADK Development UI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-webui-exposed.yaml
biupoc_url: https://poc.biu.life/ti/W0qnzGkYDj9QmwaQqX85llT-odrOsFskfYb_2HqR9-TbZ630qAUt46iM-_6R-GgnQtUIBQgk91pohR3fad-2_QGfs5teZ-qAbFPeL0Mylg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-webui-exposed.yaml
- https://cve.imfht.com/poc_detail/9dd933f125f2a01210b147040991b88894bc1896?lang=en
- https://s4e.io/tools/google-adk-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/google/adk-web
---

# google-adk-webui-exposed: Google ADK Development UI Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W0qnzGkYDj9QmwaQqX85llT-odrOsFskfYb_2HqR9-TbZ630qAUt46iM-_6R-GgnQtUIBQgk91pohR3fad-2_QGfs5teZ-qAbFPeL0Mylg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Google ADK Development UI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the exposure of the Google Agent Development Kit (ADK) Development UI, which may lead to sensitive information disclosure or unauthorized access.

## PoC

```yaml
id: google-adk-webui-exposed

info:
  name: Google ADK Development UI Exposure
  author: princechaddha
  severity: unknown
  description: |
    Detects the exposure of the Google Agent Development Kit (ADK) Development UI, which may lead to sensitive information disclosure or unauthorized access.
  reference:
    - https://google.github.io/adk-docs/
    - https://github.com/google/adk-samples
  metadata:
    max-request: 1
    verified: true
    shodan-query: http.html:"Agent Development Kit Dev UI"
  tags: adk,exposure,google,ai,agent,devops,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/dev-ui/"

    matchers:
      - type: word
        part: body
        words:
          - "<title>Agent Development Kit Dev UI</title>"
# digest: 4a0a0047304502202a0a269b33cfc8bc8fb8bf0ee314929bcbf9499e3bf74fb52b813382c5f949cc022100b3adb3aa17cfcba042f49770482fe2bb38e35d7fc5b2525b2d04b7787d6c635b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_google-adk-webui-exposed-google-adk-development-ui-exposure.yaml`](../../pocs/2025/2025_google-adk-webui-exposed-google-adk-development-ui-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/google-adk-webui-exposed.yaml
- https://cve.imfht.com/poc_detail/9dd933f125f2a01210b147040991b88894bc1896?lang=en
- https://s4e.io/tools/google-adk-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.5
- https://github.com/google/adk-web
