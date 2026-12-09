---
title: 'azure-security-solutions-update-unalerted: Azure Security Solutions Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Security Solutions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solutions-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/hzsyTg0-cWsk5y-62vpoFEdGS7dXLZ3ld35RiuO1bFci0jDjJVQUnAJKAgd6R8WjhAOyUtjuJJWzL_vKSplcNv6O2U-d6QF3eF2xvzlZiZFk0wIxXPHILf_sLnhNDZXs_FkEs6jXCuo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solutions-update-unalerted.yaml
- https://learn.microsoft.com/en-us/answers/questions/1823245/how-to-create-an-activity-log-alert-for-create-or
- https://help.drata.com/en/articles/9828843-test-248-azure-log-alert-for-create-or-update-security-solution
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:b8324e6716ec0333b9b8341d4933778d
- https://www.binadox.com/blog/binadox-article-create-or-update-security-solution-alert/
- https://support.icompaas.com/support/solutions/articles/62000234040-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution-automated-
- https://support.icompaas.com/support/solutions/articles/62000219868-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_security_group_solution_alert_create_update
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-security-solutions-update-unalerted: Azure Security Solutions Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hzsyTg0-cWsk5y-62vpoFEdGS7dXLZ3ld35RiuO1bFci0jDjJVQUnAJKAgd6R8WjhAOyUtjuJJWzL_vKSplcNv6O2U-d6QF3eF2xvzlZiZFk0wIxXPHILf_sLnhNDZXs_FkEs6jXCuo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Security Solutions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create" or "Update Security Solution" events are triggered in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the alert condition that this conformity rule searches for is 'Whenever the Security Activity Log "Create or Update Security Solutions (Microsoft.Security/securitySolutions)" has "any" level, with "any" status and event is initiated by "any".

## PoC

```yaml
id: azure-security-solutions-update-unalerted
info:
  name: Azure Security Solutions Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create" or "Update Security Solution" events are triggered in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the alert condition that this conformity rule searches for is 'Whenever the Security Activity Log "Create or Update Security Solutions (Microsoft.Security/securitySolutions)" has "any" level, with "any" status and event is initiated by "any".
  impact: |
    Without proper alert rules configured for monitoring "Create or Update Security Solution" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Create or Update Security Solution" events by setting the alert condition to "Microsoft.Security/securitySolutions/write" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,security-solutions,azure-cloud-config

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
          - "Microsoft.Security/securitySolutions/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update Security Solution events"'
# digest: 4a0a00473045022060e803cda61b9f097a57205a60060144d8a602c8c63f02f46c73b5f7475d562a022100b3392cbb2987900b7e0d9ab15c8113c153541d89619cd74f32c8bb1325a22645:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-security-solutions-update-unalerted-azure-security-solutions-create-update-alert-not.yaml`](../../pocs/2025/2025_azure-security-solutions-update-unalerted-azure-security-solutions-create-update-alert-not.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-solutions-update-unalerted.yaml
- https://learn.microsoft.com/en-us/answers/questions/1823245/how-to-create-an-activity-log-alert-for-create-or
- https://help.drata.com/en/articles/9828843-test-248-azure-log-alert-for-create-or-update-security-solution
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:b8324e6716ec0333b9b8341d4933778d
- https://www.binadox.com/blog/binadox-article-create-or-update-security-solution-alert/
- https://support.icompaas.com/support/solutions/articles/62000234040-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution-automated-
- https://support.icompaas.com/support/solutions/articles/62000219868-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_security_group_solution_alert_create_update
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
