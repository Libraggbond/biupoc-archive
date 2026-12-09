---
title: 'nextcloudpi-dashboard: NextcloudPi Dashboard - Exposed'
cve: ''
severity: 高危
type: ''
vendor: nextcloud
product: NextcloudPi Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nextcloudpi-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/6uEWHp1AI7rmanEZgw1DR1f0KlPChBf48vh7QXmk7hga1VYy43Y-KUwSifETumgMHeDA6uL8Sm_lYd6jIUV_CNY
references:
- https://pentest-tools.com/vulnerabilities-exploits/nextcloudpi-dashboard-exposed_27192
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://help.nextcloud.com/t/security-disclosure-in-nextcloudpi-web-panel-configuration-disclosure-via-html-source/227518
- https://github.com/nextcloud/nextcloudpi/security/advisories/GHSA-m597-72v7-j982
---

# nextcloudpi-dashboard: NextcloudPi Dashboard - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6uEWHp1AI7rmanEZgw1DR1f0KlPChBf48vh7QXmk7hga1VYy43Y-KUwSifETumgMHeDA6uL8Sm_lYd6jIUV_CNY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NextcloudPi Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed NextcloudPi dashboard instances. NextcloudPi dashboard is typically accessible on port 4443 and should not be exposed to the internet as it provides administrative access to the NextcloudPi instance.

## PoC

```yaml
id: nextcloudpi-dashboard

info:
  name: NextcloudPi Dashboard - Exposed
  author: ritikchaddha
  severity: high
  description: |
    Detects exposed NextcloudPi dashboard instances. NextcloudPi dashboard is typically accessible on port 4443 and should not be exposed to the internet as it provides administrative access to the NextcloudPi instance.
  remediation: |
    Restrict access to the NextcloudPi dashboard to trusted IP addresses only. Use a VPN or firewall rules to limit access.
  reference:
    - https://github.com/nextcloud/nextcloudpi
  metadata:
    verified: true
    max-request: 1
    vendor: nextcloud
    product: nextcloudpi
    shodan-query: title:"NextcloudPi Panel"
    fofa-query: title="NextcloudPi Panel"
  tags: nextcloud,nextcloudpi,dashboard,misconfig,exposed,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/?app=config"

    matchers:
      - type: dsl
        dsl:
          - "contains_any(body, 'Power Off', 'Nextcloud configuration')"
          - "status_code==200"
        condition: and
# digest: 4a0a0047304502206e5c9b309ac289c251b4c957fb1525737453a38ccf7ac03c1bc0eb3afaf45bc2022100af296b1433d233c22a389282e5308f9cef06ea486925bd7ccedc6fb18aa5039c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nextcloudpi-dashboard-nextcloudpi-dashboard-exposed.yaml`](../../pocs/2025/2025_nextcloudpi-dashboard-nextcloudpi-dashboard-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nextcloudpi-dashboard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/nextcloudpi-dashboard-exposed_27192
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://help.nextcloud.com/t/security-disclosure-in-nextcloudpi-web-panel-configuration-disclosure-via-html-source/227518
- https://github.com/nextcloud/nextcloudpi/security/advisories/GHSA-m597-72v7-j982
