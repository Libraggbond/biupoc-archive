---
title: 'azure-public-ip-delete-unalerted: Azure Public IP Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Public IP Delete Unalerted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-public-ip-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/oLXJQAnb_vcfs1YxFX0t6IfXyOaBFuxFI7uFj4NL5AvDS2gdLmIDwJgFcbs1hFB-4R2aKp7UKu0I702L3vD8JRUlYKBpzCs81QX6HxnkyjVT0kVpuRiApeTx
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-public-ip-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-public-ip-alert/
- https://help.drata.com/en/articles/9828829-test-244-azure-log-alert-for-delete-public-ip-address
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-alert-delete-public-ip-addr/
- https://hub.prowler.com/check/monitor_alert_delete_public_ip_address_rule
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-public-ip-delete-unalerted: Azure Public IP Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oLXJQAnb_vcfs1YxFX0t6IfXyOaBFuxFI7uFj4NL5AvDS2gdLmIDwJgFcbs1hFB-4R2aKp7UKu0I702L3vD8JRUlYKBpzCs81QX6HxnkyjVT0kVpuRiApeTx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Public IP Delete Unalerted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that activity log alerts are used to detect "Delete Public IP Address" events within your Microsoft Azure cloud account. An activity log alert gets activated when a new activity log event that matches the condition specified in the alert occurs.

## PoC

```yaml
id: azure-public-ip-delete-unalerted
info:
  name: Azure Public IP Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that activity log alerts are used to detect "Delete Public IP Address" events within your Microsoft Azure cloud account. An activity log alert gets activated when a new activity log event that matches the condition specified in the alert occurs.
  impact: |
    Without proper alert rules configured for monitoring "Delete Public IP Address" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Delete Public IP Address" events by setting the alert condition to "Microsoft.Network/publicIPAddresses/delete" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,public-ip,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("id", AlertData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert list --output json --query '[?(enabled==`true`)].id'

    extractors:
      - type: json
        name: alertList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert show --ids "$id"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - '"equals": "Microsoft.Network/publicIPAddresses/delete"'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Public IP Address events"'
# digest: 4a0a0047304502200e112f7f8d29987e133243244bd0bc9c6f45879315e587bf3bacd22804f5f4cb022100d92460d59143fd725fdfaf3d33d34b9f8845ab877ac626acadd3ff14333f45ff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-public-ip-delete-unalerted-azure-public-ip-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-public-ip-delete-unalerted-azure-public-ip-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-public-ip-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-public-ip-alert/
- https://help.drata.com/en/articles/9828829-test-244-azure-log-alert-for-delete-public-ip-address
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-alert-delete-public-ip-addr/
- https://hub.prowler.com/check/monitor_alert_delete_public_ip_address_rule
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
