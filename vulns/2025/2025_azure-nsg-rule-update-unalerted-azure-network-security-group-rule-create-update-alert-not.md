---
title: 'azure-nsg-rule-update-unalerted: Azure Network Security Group Rule Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/gcSM5oBRW1ILy6ffhUM5QP6rp-fAuHkgCTduFLSnM4HPqoe83Q9XRTNF6-F1yLbt6M5tmINd4dTV1Rlf_JtNp7Mah8FDiMWVQkOjjFhsKKw3Q3ICScLMAsD6LmpOhgdq7-Cc5adTXhpMzUA3gUoX
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-update-unalerted.yaml
- https://www.binadox.com/blog/binadox-article-create-update-network-security-group-rule-alert-in-use/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-network-security-group-alert-in-use.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://medium.com/@pradeepgupta_9558/azure-nsg-change-alerts-using-azure-monitor-service-e37e4760d6ca
- https://docs.datadoghq.com/security/default_rules/def-000-9q9/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:bdf287fc77b8922b0d3d41991abeca04
- https://help.drata.com/en/articles/9828841-test-246-azure-log-alert-for-create-or-update-network-security-group
- https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-nsg-rule-update-unalerted: Azure Network Security Group Rule Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gcSM5oBRW1ILy6ffhUM5QP6rp-fAuHkgCTduFLSnM4HPqoe83Q9XRTNF6-F1yLbt6M5tmINd4dTV1Rlf_JtNp7Mah8FDiMWVQkOjjFhsKKw3Q3ICScLMAsD6LmpOhgdq7-Cc5adTXhpMzUA3gUoX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create" or "Update Network Security Group Rule" events are triggered within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the alert condition required is 'Whenever the Administrative Activity Log "Create or Update Security Rule (networkSecurityGroups/securityRules)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-nsg-rule-update-unalerted
info:
  name: Azure Network Security Group Rule Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create" or "Update Network Security Group Rule" events are triggered within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the alert condition required is 'Whenever the Administrative Activity Log "Create or Update Security Rule (networkSecurityGroups/securityRules)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Without proper alert rules configured for monitoring "Create or Update Network Security Group Rule" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Create or Update Network Security Group Rule" events by setting the alert condition to "Microsoft.Network/networkSecurityGroups/securityRules/write" and ensuring that an action group is attached to manage notifications.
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
          - "Microsoft.Network/networkSecurityGroups/securityRules/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " does not have the correct alert configuration for Create/Update Network Security Group Rule events"'
# digest: 4a0a00473045022061652f2db8c35da403bef6af2251247938a533dbeb2947dc9c4f381b8f0f2e34022100a6dd93ef6e81a6c225bc305177cf63b44e9dd76048628a0644090f7b70010eb2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-rule-update-unalerted-azure-network-security-group-rule-create-update-alert-not.yaml`](../../pocs/2025/2025_azure-nsg-rule-update-unalerted-azure-network-security-group-rule-create-update-alert-not.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-nsg-rule-update-unalerted.yaml
- https://www.binadox.com/blog/binadox-article-create-update-network-security-group-rule-alert-in-use/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-network-security-group-alert-in-use.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://medium.com/@pradeepgupta_9558/azure-nsg-change-alerts-using-azure-monitor-service-e37e4760d6ca
- https://docs.datadoghq.com/security/default_rules/def-000-9q9/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:bdf287fc77b8922b0d3d41991abeca04
- https://help.drata.com/en/articles/9828841-test-246-azure-log-alert-for-create-or-update-network-security-group
- https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
