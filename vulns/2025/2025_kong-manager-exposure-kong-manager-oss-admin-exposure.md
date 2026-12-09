---
title: 'kong-manager-exposure: Kong Manager OSS/Admin - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Kong Manager OSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/kong-manager-exposure.yaml
biupoc_url: https://poc.biu.life/ti/Us_isn1589k-acMNQEx4C1EKa-uBYRcgbNVxZEICOtw7UaPwFFZrYo0_zqKBAV-O_PNA5tdToAfpDQPMmX6Ymwbpiuvx
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/kong-manager-exposure.yaml
- https://github.com/Kong/kong-manager
- https://developer.konghq.com/gateway/kong-manager/configuration/
- https://github.com/Kong/kong/discussions/13795
- https://cve.imfht.com/poc_detail/324b6aa98950394db9b40c50bace1ce327c47987
- https://developer.konghq.com/gateway/kong-manager/
- https://www.acunetix.com/vulnerabilities/web/unprotected-kong-gateway-admin-api-interface/
---

# kong-manager-exposure: Kong Manager OSS/Admin - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Us_isn1589k-acMNQEx4C1EKa-uBYRcgbNVxZEICOtw7UaPwFFZrYo0_zqKBAV-O_PNA5tdToAfpDQPMmX6Ymwbpiuvx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kong Manager OSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Kong Manager (OSS/Admin) interface accessible without authentication.

## PoC

```yaml
id: kong-manager-exposure

info:
  name: Kong Manager OSS/Admin - Exposure
  author: Krishna Jaishwal
  severity: medium
  description: |
    Exposed Kong Manager (OSS/Admin) interface accessible without authentication.
  reference:
    - http://github.com/Kong/kong-manager
  metadata:
    max-request: 1
    verified: true
    shodan-query: title:"Kong Manager"
  tags: kong,manager,misconfig,exposure,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - "contains_any(body,'Kong Manager OSS','Kong Admin','kconfig.js')"
          - 'contains(content_type, "text/html")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a00483046022100bc1fb3278ca23d3ac6002227b0a38e0aa15ff4815ed2c5d0916d1ce4607d97d1022100ff7229eb8d1dfaebf7d00f634a99ef02e08f814095e913cce0a3a3784fb69d67:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kong-manager-exposure-kong-manager-oss-admin-exposure.yaml`](../../pocs/2025/2025_kong-manager-exposure-kong-manager-oss-admin-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/kong-manager-exposure.yaml
- https://github.com/Kong/kong-manager
- https://developer.konghq.com/gateway/kong-manager/configuration/
- https://github.com/Kong/kong/discussions/13795
- https://cve.imfht.com/poc_detail/324b6aa98950394db9b40c50bace1ce327c47987
- https://developer.konghq.com/gateway/kong-manager/
- https://www.acunetix.com/vulnerabilities/web/unprotected-kong-gateway-admin-api-interface/
