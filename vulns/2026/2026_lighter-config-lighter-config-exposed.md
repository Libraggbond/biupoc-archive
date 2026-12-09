---
title: 'lighter-config: Lighter - Config Exposed'
cve: ''
severity: 中危
type: ''
vendor: exacaster
product: lighter
published: '2026-11-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/lighter-config.yaml
biupoc_url: https://poc.biu.life/ti/SkkhQdJfjpdCy7MtYZOmalpQMsT-talKo6fJ_YEkQi3ENtbySIGpfxFHeYIlgY80oxLbsIsLSII
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/lighter-config.yaml
---

# lighter-config: Lighter - Config Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SkkhQdJfjpdCy7MtYZOmalpQMsT-talKo6fJ_YEkQi3ENtbySIGpfxFHeYIlgY80oxLbsIsLSII) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：lighter
- **收录日期**：2026-11-09
- **PoC 状态**：Public

## 描述

Detects if the config page of the Lighter server is exposed, it is an opensource REST application for interacting with Apache Spark on Kubernetes or Apache Hadoop YARN.

## PoC

```yaml
id: lighter-config

info:
  name: Lighter - Config Exposed
  author: icarot
  severity: medium
  description: |
    Detects if the config page of the Lighter server is exposed, it is an opensource REST application for interacting with Apache Spark on Kubernetes or Apache Hadoop YARN.
  reference:
    - https://github.com/exacaster/lighter
  metadata:
    max-request: 1
    vendor: exacaster
    product: lighter
    shodan-query: title:"Lighter"
  tags: lighter,exacaster,spark,config,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/lighter/api/configuration"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'sparkHistoryServerUrl'
          - 'externalLogsUrlTemplate'
          - 'sessionConfiguration'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022074de703a8019107ed3370e72e03a982ec9338817e34daba7bb9a033af782267802205a2a8979f634afb19071f427a8a6b45a8de11c51331f2d63a4df4bd85635b6dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_lighter-config-lighter-config-exposed.yaml`](../../pocs/2026/2026_lighter-config-lighter-config-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/lighter-config.yaml
