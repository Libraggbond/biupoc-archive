---
title: 'azure-nsg-delete-unalerted: Azure Network Security Group Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Network Security Group
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/aZZDRZpq-_eFDRtSN81nSyPAu8ITHT8lO8bbDF2ui4desGBoomLXPz66wQ41-fVxrrw9PXQIazxD2UaBPDV2x5zjH9fV3_58k3yD-tIgMZF79ZNINZbTQh4p2w0kHUPGfcPx_A
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-network-security-group-alert-in-use.html
- https://docs.datadoghq.com/security/default_rules/def-000-rhj/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:8e74c6cdc853d54e28dd7725cc24cb52
- https://support.icompaas.com/support/solutions/articles/62000219867-ensure-that-activity-log-alert-exists-for-the-delete-network-security-group-rule
- https://www.binadox.com/blog/binadox-article-delete-network-security-group-alert-in-use/
- https://support.icompaas.com/support/solutions/articles/62000234043-ensure-that-activity-log-alert-exists-for-delete-network-security-group-automated-
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-network-security-group
- https://docs.datadoghq.com/security/default_rules/rzw-eru-lnp/
---

# azure-nsg-delete-unalerted: Azure Network Security Group Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aZZDRZpq-_eFDRtSN81nSyPAu8ITHT8lO8bbDF2ui4desGBoomLXPz66wQ41-fVxrrw9PXQIazxD2UaBPDV2x5zjH9fV3_58k3yD-tIgMZF79ZNINZbTQh4p2w0kHUPGfcPx_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Network Security Group
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Delete Network Security Group" events in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Administrative Activity Log "Delete Network Security Group (networkSecurityGroups)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-nsg-delete-unalerted
info:
  name: Azure Network Security Group Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Delete Network Security Group" events in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Administrative Activity Log "Delete Network Security Group (networkSecurityGroups)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Without proper alert rules configured for monitoring "Delete Network Security Group" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Configure alert rules to monitor and notify on "Delete Network Security Group" events by setting the alert condition to "Microsoft.Network/networkSecurityGroups/delete" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,network-security-group,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("nsg", AlertData);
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
      az monitor activity-log alert show --ids "$nsg" --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Network/networkSecurityGroups/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " does not have the correct alert configuration for Delete Network Security Group events"'
# digest: 4a0a0047304502204e3355a4baf57150230afa270354d3bfedacc86d72d5b8ee14ad12085e8303e5022100fb9273c6cebbd6f54cacad733f3b5d3ba0c4fca378008912d9982f24a8fcb407:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-delete-unalerted-azure-network-security-group-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-nsg-delete-unalerted-azure-network-security-group-delete-alert-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-delete-unalerted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-network-security-group-alert-in-use.html
- https://docs.datadoghq.com/security/default_rules/def-000-rhj/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:8e74c6cdc853d54e28dd7725cc24cb52
- https://support.icompaas.com/support/solutions/articles/62000219867-ensure-that-activity-log-alert-exists-for-the-delete-network-security-group-rule
- https://www.binadox.com/blog/binadox-article-delete-network-security-group-alert-in-use/
- https://support.icompaas.com/support/solutions/articles/62000234043-ensure-that-activity-log-alert-exists-for-delete-network-security-group-automated-
- https://learn.microsoft.com/en-us/azure/virtual-network/manage-network-security-group
- https://docs.datadoghq.com/security/default_rules/rzw-eru-lnp/
