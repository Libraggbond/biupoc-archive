---
title: 'flow-config-exposure: Flow Configuration - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: flow config exposure
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/flow-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/PR9AKvi9c21UdSF272MLdWuoogyvHEZK0QcaNUoNvOIUsQLKiR2atsw4C1jV4jou4eZ9i0mSjwi89t-gp6Axw7U
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/flow-configuration-exposure_28457
- https://s4e.io/tools/flow-configuration-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/4b1875a2a4b77796848b45e3458a932790f5a3ca
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20572921471
---

# flow-config-exposure: Flow Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PR9AKvi9c21UdSF272MLdWuoogyvHEZK0QcaNUoNvOIUsQLKiR2atsw4C1jV4jou4eZ9i0mSjwi89t-gp6Axw7U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：flow config exposure
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects an exposed Flow configuration file. These files may contain sensitive information such as credentials, internal endpoints, or environment settings.

## PoC

```yaml
id: flow-config-exposure

info:
  name: Flow Configuration - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detects an exposed Flow configuration file. These files may contain sensitive information such as credentials, internal endpoints, or environment settings.
  reference:
    - https://flow.org/en/docs/config/
  metadata:
    max-request: 1
  tags: exposure,config,flow,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.flowconfig"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "[include]"
          - "[ignore]"
          - "build"
          - "lib"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022042e35c748f41b08e26722fd566c105eaf39bae4f23ed002f7a3552fb5151a7ca02201052db7112e1d7dfc8b24fe9e70ecdf20f8152186e45e139ed8ec56e367547a4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_flow-config-exposure-flow-configuration-exposure.yaml`](../../pocs/2026/2026_flow-config-exposure-flow-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/flow-config-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://pentest-tools.com/vulnerabilities-exploits/flow-configuration-exposure_28457
- https://s4e.io/tools/flow-configuration-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://cve.imfht.com/poc_detail/4b1875a2a4b77796848b45e3458a932790f5a3ca
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20572921471
