---
title: 'fleetcart-installer: FleetCart Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: fleetcart-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fleetcart-installer.yaml
biupoc_url: https://poc.biu.life/ti/iT9r096GAU2Neb6XGKsjBTluahKvzi6S_qJllIV6ztsfG5ImQqo--e061vv0znWEprdCxBp3RQcGJnzlpgI0TxGMZ5l8AwSg_JfJ
references:
- https://s4e.io/tools/fleetcart-installation-page-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://docs.envaysoft.com/Installation/Index.html
- https://landing.fleetcart.envaysoft.com/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/installers/fleetcart-installer.yaml
---

# fleetcart-installer: FleetCart Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iT9r096GAU2Neb6XGKsjBTluahKvzi6S_qJllIV6ztsfG5ImQqo--e061vv0znWEprdCxBp3RQcGJnzlpgI0TxGMZ5l8AwSg_JfJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：fleetcart-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed FleetCart setup installation pages which could allow unauthorized access or information disclosure.

## PoC

```yaml
id: fleetcart-installer

info:
  name: FleetCart Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed FleetCart setup installation pages which could allow unauthorized access or information disclosure.
  reference:
    - https://codecanyon.net/item/fleetcart-laravel-ecommerce-system/23014826
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"FleetCart - Installation"
  tags: misconfig,install,exposure,fleetcart,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "FleetCart - Installation"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100835cf00779d9fd08872b731baeaf60004346462ec9134009613d50f8c4a30e6b02204edb77afcedc1e2c4123802a5a4d08ad31fe4614c4422d93eebd86fbe76e810b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fleetcart-installer-fleetcart-installation-page-exposure.yaml`](../../pocs/2025/2025_fleetcart-installer-fleetcart-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fleetcart-installer.yaml
- https://s4e.io/tools/fleetcart-installation-page-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://docs.envaysoft.com/Installation/Index.html
- https://landing.fleetcart.envaysoft.com/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/installers/fleetcart-installer.yaml
