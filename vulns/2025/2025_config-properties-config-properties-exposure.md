---
title: 'config-properties: Config Properties Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: config properties
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-properties.yaml
biupoc_url: https://poc.biu.life/ti/uNL1EEbShCMUQ1n39m6nptypv0os5ThJiW0BvQowiaPVkMW1MgCRCnzm0_84U2XUGAZuyf3aP0vF7w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-properties.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures/configs
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.spring.io/spring-boot/api/rest/actuator/configprops.html
- https://beaglesecurity.com/blog/vulnerability/properties-file-exposure.html
---

# config-properties: Config Properties Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uNL1EEbShCMUQ1n39m6nptypv0os5ThJiW0BvQowiaPVkMW1MgCRCnzm0_84U2XUGAZuyf3aP0vF7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：config properties
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Config Properties were exposed.

## PoC

```yaml
id: config-properties

info:
  name: Config Properties Exposure
  author: j4vaovo,DhiyaneshDK
  severity: high
  description: Config Properties were exposed.
  reference:
    - https://twitter.com/win3zz/status/1657624974851702784/photo/1
  metadata:
    verified: true
    max-request: 3
  tags: exposure,config,properties,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.properties"
      - "{{BaseURL}}/config.properties.bak"
      - "{{BaseURL}}/ui_config.properties"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - 'jdbc:[a-z:]+://[A-Za-z0-9\.\-_:;=/@?,&]+'
          - '((?i)password|pwd|pass|secretkey)='
        condition: or

      - type: word
        part: header
        words:
          - "text/plain"
          - "bytes"
        condition: or

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022050524f41c5e193c893e497d8460048d2ae680cc65320d9cdef4af34519401190022100bce716f788e7c23015816723413394d2e0e27073e1d6c77f0d59b7f7814387de:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_config-properties-config-properties-exposure.yaml`](../../pocs/2025/2025_config-properties-config-properties-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-properties.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposures/configs
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.spring.io/spring-boot/api/rest/actuator/configprops.html
- https://beaglesecurity.com/blog/vulnerability/properties-file-exposure.html
