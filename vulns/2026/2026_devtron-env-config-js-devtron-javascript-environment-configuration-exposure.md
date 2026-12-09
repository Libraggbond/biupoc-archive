---
title: 'devtron-env-config-js: Devtron JavaScript Environment Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: devtron-labs
product: devtron-env-config-js
published: '2026-04-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/devtron-env-config-js.yaml
biupoc_url: https://poc.biu.life/ti/CbAtbqGaNjSc_Zx1fsVf5Bnrt1xKuc-ijZFbMuV7Jvp6LF2ZdR8HJd1ZyxKwpBkJquxj86HpZAWuPIWFTlSD37AYYpIJcDC0C8I8OSMRVruh6980rJ53o8qLVRA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/devtron-env-config-js.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15870
---

# devtron-env-config-js: Devtron JavaScript Environment Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CbAtbqGaNjSc_Zx1fsVf5Bnrt1xKuc-ijZFbMuV7Jvp6LF2ZdR8HJd1ZyxKwpBkJquxj86HpZAWuPIWFTlSD37AYYpIJcDC0C8I8OSMRVruh6980rJ53o8qLVRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：devtron-env-config-js
- **收录日期**：2026-04-16
- **PoC 状态**：Public

## 描述

Devtron JavaScript environment configuration file was identified at /dashboard/env-config.js, exposing internal API endpoints and feature flag settings.

## PoC

```yaml
id: devtron-env-config-js

info:
  name: Devtron JavaScript Environment Configuration - Exposure
  author: johnk3r
  severity: low
  description: |
   Devtron JavaScript environment configuration file was identified at /dashboard/env-config.js, exposing internal API endpoints and feature flag settings.
  reference:
    - https://github.com/devtron-labs/devtron
  metadata:
    verified: true
    max-request: 1
    vendor: devtron-labs
    product: devtron
    shodan-query: http.title:"Devtron"
    fofa-query: title="Devtron"
  tags: javascript,config,exposure,devtron

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard/env-config.js"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "window._env_", "CENTRAL_API_ENDPOINT", "DEVTRON_APP_DETAILS_POLLING_INTERVAL")'
          - 'contains(content_type, "application/javascript")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a004730450220565f017b9128cd9d1929961a2d55da555553fc2c20393ba1375ae262307d7cb40221008ecc55baeaf618ac94843d1ab3b1d786d2a29b366fc5a77f4a4d78bae60726a7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_devtron-env-config-js-devtron-javascript-environment-configuration-exposure.yaml`](../../pocs/2026/2026_devtron-env-config-js-devtron-javascript-environment-configuration-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/devtron-env-config-js.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/15870
