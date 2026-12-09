---
title: 'azure-nsg-rule-delete-unalerted: Azure NSG Rule Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG Rule Delete Unalerted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/9gUHpsHwyeKz61N18SGPWh4QzqQLTbfqLiSofyi2UVOYFqT-m4iZ-m6kfg5TCkHMYUo7GtTfQKOsHvWiFl_JQquxVNXPXAfi-TUHD5K4rLcgkZ09NDId5Hfx
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.binadox.com/blog/binadox-article-delete-network-security-group-rule-alert-in-use/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
---

# azure-nsg-rule-delete-unalerted: Azure NSG Rule Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9gUHpsHwyeKz61N18SGPWh4QzqQLTbfqLiSofyi2UVOYFqT-m4iZ-m6kfg5TCkHMYUo7GtTfQKOsHvWiFl_JQquxVNXPXAfi-TUHD5K4rLcgkZ09NDId5Hfx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG Rule Delete Unalerted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Delete Network Security Group Rule" events in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Administrative Activity Log "Delete Security Rule (networkSecurityGroups/securityRules)" has "any" level with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-nsg-rule-delete-unalerted
info:
  name: Azure NSG Rule Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Delete Network Security Group Rule" events in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Administrative Activity Log "Delete Security Rule (networkSecurityGroups/securityRules)" has "any" level with "any" status and event is initiated by "any"'.
  impact: |
    Without proper alert rules configured for monitoring "Delete Network Security Group Rule" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Delete Network Security Group Rule" events by setting the alert condition to "Microsoft.Network/networkSecurityGroups/securityRules/delete" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,network-security,azure-cloud-config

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
      az monitor activity-log alert show --ids "$id" --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Network/networkSecurityGroups/securityRules/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Network Security Group Rule events"'
# digest: 4a0a0047304502206a45bd894127c5e10f2a68788b24bbebe08a41a2f26e7381de4eef34e25750cb022100c508145ae068335ed5515a5d1db23b8a0bf49bcc83ec154da59e11d3b0cc5bed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-rule-delete-unalerted-azure-nsg-rule-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-nsg-rule-delete-unalerted-azure-nsg-rule-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.binadox.com/blog/binadox-article-delete-network-security-group-rule-alert-in-use/
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
