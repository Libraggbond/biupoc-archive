---
title: 'azure-policy-assignment-create-alert-missing: Azure Policy Assignment Create Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Policy Assignment
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-policy-assignment-create-alert-missing.yaml
biupoc_url: https://poc.biu.life/ti/y73FAzZx7jHiQ0R6gQU8sytwWo873WtJ4a3hCLoGzZwjn6s-0iKzx9jQ8Ga1jsk8YqzaeNTWSmioeEr99nEnlYdyz9KZc_UAjcV-whk2P6V_f8mfQ6CTBgaYVxuN9PMLQKn2xw
references:
- https://help.drata.com/en/articles/9828827-test-243-azure-log-alert-for-create-policy-assignment
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-alert-for-create-policy-assignment-events.html
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_policy_assignment_alert_create_update
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:20b6e570d1b01d1d54809976c83190fa
- https://docs.datadoghq.com/security/default_rules/def-000-qnx/
- https://hub.flowpipe.io/mods/turbot/azure_cis/pipelines/azure_cis.pipeline.cis_v300_6_2_1
- https://support.icompaas.com/support/solutions/articles/62000229911-ensure-that-activity-log-alert-exists-for-create-policy-assignment
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-policy-assignment-create-alert-missing: Azure Policy Assignment Create Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y73FAzZx7jHiQ0R6gQU8sytwWo873WtJ4a3hCLoGzZwjn6s-0iKzx9jQ8Ga1jsk8YqzaeNTWSmioeEr99nEnlYdyz9KZc_UAjcV-whk2P6V_f8mfQ6CTBgaYVxuN9PMLQKn2xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Policy Assignment
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Create Policy Assignment" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Policy Activity Log "Create policy assignment (policyAssignments)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-policy-assignment-create-alert-missing
info:
  name: Azure Policy Assignment Create Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Create Policy Assignment" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Policy Activity Log "Create policy assignment (policyAssignments)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Not having a specific alert for policy assignment creation events can lead to missing critical activities that could affect the security and compliance of your Azure environment.
  remediation: |
    Configure an Azure activity log alert for "Create Policy Assignment" events to ensure compliance and enhance security monitoring.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,azure-monitor,azure-cloud-config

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

    matchers:
      - type: word
        words:
          - "Microsoft.Authorization/policyAssignments/write"

    extractors:
      - type: dsl
        dsl:
          - 'id + " alert does not detect Create Policy Assignment events"'
# digest: 4b0a00483046022100c3a2444d53f9ef68e367ec335223cd20acdd4869b32df16aec2974de80de73d50221008460fa62806a45f0ef9b255c1de321029b0578ee2599fda79a6a04ef90ff30c6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-policy-assignment-create-alert-missing-azure-policy-assignment-create-alert-not-conf.yaml`](../../pocs/2025/2025_azure-policy-assignment-create-alert-missing-azure-policy-assignment-create-alert-not-conf.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-policy-assignment-create-alert-missing.yaml
- https://help.drata.com/en/articles/9828827-test-243-azure-log-alert-for-create-policy-assignment
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-alert-for-create-policy-assignment-events.html
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_policy_assignment_alert_create_update
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:20b6e570d1b01d1d54809976c83190fa
- https://docs.datadoghq.com/security/default_rules/def-000-qnx/
- https://hub.flowpipe.io/mods/turbot/azure_cis/pipelines/azure_cis.pipeline.cis_v300_6_2_1
- https://support.icompaas.com/support/solutions/articles/62000229911-ensure-that-activity-log-alert-exists-for-create-policy-assignment
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
