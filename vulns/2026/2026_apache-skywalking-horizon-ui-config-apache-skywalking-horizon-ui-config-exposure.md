---
title: 'apache-skywalking-horizon-ui-config: Apache SkyWalking Horizon UI - Config Exposure'
cve: ''
severity: 低危
type: ''
vendor: apache
product: skywalking-horizon-ui
published: '2026-10-15'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-skywalking-horizon-ui-config.yaml
biupoc_url: https://poc.biu.life/ti/TKOUPXtlf3FXP6effiIVdgelOmkgtUNuo-heSAvbxe88S6xN0WmFGysYMn36sOj2Q5R7A-olJUtOi0x_hlcUCVpQ7MnpUW0vDYLT098aD-uVv-OPcO9ypnTjnlWc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-skywalking-horizon-ui-config.yaml
---

# apache-skywalking-horizon-ui-config: Apache SkyWalking Horizon UI - Config Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TKOUPXtlf3FXP6effiIVdgelOmkgtUNuo-heSAvbxe88S6xN0WmFGysYMn36sOj2Q5R7A-olJUtOi0x_hlcUCVpQ7MnpUW0vDYLT098aD-uVv-OPcO9ypnTjnlWc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：skywalking-horizon-ui
- **收录日期**：2026-10-15
- **PoC 状态**：Public

## 描述

Detects if path /api/auth/oidc/providers and /api/auth/health of SkyWalking Horizon UI server is exposed, getting authentication information.

## PoC

```yaml
id: apache-skywalking-horizon-ui-config

info:
  name: Apache SkyWalking Horizon UI - Config Exposure
  author: icarot
  severity: low
  description: |
    Detects if path /api/auth/oidc/providers and /api/auth/health of SkyWalking Horizon UI server is exposed, getting authentication information.
  reference:
    - https://github.com/apache/skywalking-horizon-ui
  metadata:
    max-request: 2
    shodan-query: title:"SkyWalking Horizon UI"
    vendor: apache
    product: skywalking-horizon-ui
  tags: apache,skywalking-horizon-ui,config,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/auth/oidc/providers"
      - "{{BaseURL}}/api/auth/health"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - contains_all(body, '"backend":', '"configured":', '"ldap":')
          - contains_all(body, '"passwordLogin":', '"providers":')
        condition: or

      - type: word
        part: content_type
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220617ed8602540f59e07f6f66511d3be05c8b68686bbb062e15bf3a09b09aa641e0221008d922a9a60dfd2d610dfb0a53a13be4762056fcc46628689eedf549927ddf769:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-skywalking-horizon-ui-config-apache-skywalking-horizon-ui-config-exposure.yaml`](../../pocs/2026/2026_apache-skywalking-horizon-ui-config-apache-skywalking-horizon-ui-config-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/apache-skywalking-horizon-ui-config.yaml
