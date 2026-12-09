---
title: 'azure-policy-assignment-delete-unalerted: Azure Policy Assignment Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure policy assignment
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-policy-assignment-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/M0ZoXDqf1AcViZodnsZbRWmgqS6FVgFGq_iG64flSj3C__bWi6ul2zXpEx-_CmyBSHWIHt4gMhfV8AxfiahIpM0tua_1YUPvnKgL3Irb0ocJSrrtAOhusNrwKkF2uqgCIF-3
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-policy-assignment-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://help.drata.com/en/articles/9828840-test-245-azure-log-alert-for-delete-policy-assignment
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:53f49755f45b7fc5dc03aa37512dfbb2
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_policy_assignment_alert_delete
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-policy-assignment-alert-in-use.html
- https://www.binadox.com/blog/binadox-article-delete-policy-assignment-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/def-000-d1v/
- https://security.snyk.io/rules/cloud/SNYK-CC-00693
---

# azure-policy-assignment-delete-unalerted: Azure Policy Assignment Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M0ZoXDqf1AcViZodnsZbRWmgqS6FVgFGq_iG64flSj3C__bWi6ul2zXpEx-_CmyBSHWIHt4gMhfV8AxfiahIpM0tua_1YUPvnKgL3Irb0ocJSrrtAOhusNrwKkF2uqgCIF-3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure policy assignment
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Delete Policy Assignment" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Policy Activity Log "Delete policy assignment (policyAssignments)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-policy-assignment-delete-unalerted
info:
  name: Azure Policy Assignment Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Delete Policy Assignment" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition used is 'Whenever the Policy Activity Log "Delete policy assignment (policyAssignments)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Failing to monitor "Delete Policy Assignment" events can lead to unauthorized policy changes that could affect resource compliance and security without notice.
  remediation: |
    Configure alert rules to monitor and notify on "Delete Policy Assignment" events by setting the alert condition to "Microsoft.Authorization/policyAssignments/delete" and ensuring that an action group is attached for notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,policy-assignment,azure-cloud-config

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
          - "Microsoft.Authorization/policyAssignments/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Policy Assignment events"'
# digest: 4b0a00483046022100a352128a09f7396a4e8c1f2856b63b542cbbf164e1ed0644bb1f0687af35d452022100b725f82f43effbac428173c9878644416cdd3f75a799a9a576bbd09b0b933ab7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-policy-assignment-delete-unalerted-azure-policy-assignment-delete-alert-not-configur.yaml`](../../pocs/2025/2025_azure-policy-assignment-delete-unalerted-azure-policy-assignment-delete-alert-not-configur.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-policy-assignment-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://help.drata.com/en/articles/9828840-test-245-azure-log-alert-for-delete-policy-assignment
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:53f49755f45b7fc5dc03aa37512dfbb2
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_policy_assignment_alert_delete
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-policy-assignment-alert-in-use.html
- https://www.binadox.com/blog/binadox-article-delete-policy-assignment-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/def-000-d1v/
- https://security.snyk.io/rules/cloud/SNYK-CC-00693
