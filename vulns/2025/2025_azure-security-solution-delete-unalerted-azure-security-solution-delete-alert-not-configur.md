---
title: 'azure-security-solution-delete-unalerted: Azure Security Solution Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Security Solution Delete Unalerted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solution-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/I_Pgklkly91MeuApnMpwf54jnUZfEoKgW2P8bi922JUcyaMWYsRTV7IKlY9HqBHoPT8hKaOmzP1hKVGm-aQUDmr866BCaKDHHq3c84GE1aYH2vk7PoHmhjWB2Qo6Vm-bjWmR
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solution-delete-unalerted.yaml
- https://help.drata.com/en/articles/9828845-test-249-azure-log-alert-for-delete-security-solution
- https://docs.datadoghq.com/security/default_rules/def-000-vb1/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:2cd199e6d1936d74248cf406182e9323
- https://www.binadox.com/blog/binadox-article-delete-security-solution-alert/
- https://support.icompaas.com/support/solutions/articles/62000229921-ensure-that-activity-log-alert-exists-for-delete-security-solution
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_security_group_solution_alert_delete
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-security-solution-delete-unalerted: Azure Security Solution Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I_Pgklkly91MeuApnMpwf54jnUZfEoKgW2P8bi922JUcyaMWYsRTV7IKlY9HqBHoPT8hKaOmzP1hKVGm-aQUDmr866BCaKDHHq3c84GE1aYH2vk7PoHmhjWB2Qo6Vm-bjWmR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Security Solution Delete Unalerted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Delete Security Solution" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition required is 'Whenever the Security Activity Log "Delete Security Solutions (Microsoft.Security/securitySolutions)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-security-solution-delete-unalerted
info:
  name: Azure Security Solution Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Delete Security Solution" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition required is 'Whenever the Security Activity Log "Delete Security Solutions (Microsoft.Security/securitySolutions)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Without proper alert rules configured for monitoring "Delete Security Solution" events, unauthorized or unwanted deletions might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Delete Security Solution" events by setting the alert condition to "Microsoft.Security/securitySolutions/delete" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,security-solution,azure-cloud-config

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
          - "Microsoft.Security/securitySolutions/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Security Solution events"'
# digest: 4a0a0047304502204b3088e815064e3fbb8c75f5d732f7adc3c668563c1727ff5b993f55c1dfc4df022100c3d693b6645a443f2d3914d42f4ef23f3be07c4ebd286e07b216dd579a01e498:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-security-solution-delete-unalerted-azure-security-solution-delete-alert-not-configur.yaml`](../../pocs/2025/2025_azure-security-solution-delete-unalerted-azure-security-solution-delete-alert-not-configur.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solution-delete-unalerted.yaml
- https://help.drata.com/en/articles/9828845-test-249-azure-log-alert-for-delete-security-solution
- https://docs.datadoghq.com/security/default_rules/def-000-vb1/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:2cd199e6d1936d74248cf406182e9323
- https://www.binadox.com/blog/binadox-article-delete-security-solution-alert/
- https://support.icompaas.com/support/solutions/articles/62000229921-ensure-that-activity-log-alert-exists-for-delete-security-solution
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_security_group_solution_alert_delete
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
