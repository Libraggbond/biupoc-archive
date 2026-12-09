---
title: 'protractor-config: Protractor Configuration Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: protractor-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/protractor-config.yaml
biupoc_url: https://poc.biu.life/ti/SObr0GxKZzZsTKN5pUYmVNHUlzDqUVzBVo6TFow_ZwB2d1UTOzujn8e8xOmirqXXYIjHRakU1KFOURGKwNT3ycs
references:
- https://s4e.io/tools/protractor-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/protractor-config.yaml
---

# protractor-config: Protractor Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SObr0GxKZzZsTKN5pUYmVNHUlzDqUVzBVo6TFow_ZwB2d1UTOzujn8e8xOmirqXXYIjHRakU1KFOURGKwNT3ycs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：protractor-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Protractor configuration file was detected.

## PoC

```yaml
id: protractor-config

info:
  name: Protractor Configuration Exposure
  author: DhiyaneshDK
  severity: low
  description: |
    Protractor configuration file was detected.
  reference:
    - https://www.protractortest.org/#/api-overview
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"protractor.conf.js"
  tags: devops,exposure,protractor,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/protractor.conf.js"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'exports.config'
          - 'capabilities:'
        condition: and

      - type: word
        part: header
        words:
          - "application/javascript"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a7c549436562b7cf1e8e9967cf932987139fe836dcce53c8985e24ce4eabd367022042d9796971bd0f2db349777b9261bd04fb0710c82262e1fc8c4237bf020b24ce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_protractor-config-protractor-configuration-exposure.yaml`](../../pocs/2025/2025_protractor-config-protractor-configuration-exposure.yaml)


## 参考链接

- https://s4e.io/tools/protractor-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/protractor-config.yaml
