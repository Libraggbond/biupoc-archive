---
title: 'azure-security-policy-update-unalerted: Azure Update Security Policy Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-policy-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/tkgYDy32Q8NyAx_zSEb0u_NuvvFx9IBeE0WS4CuwIqRKBdZf7OHCQQTWjCrh3ITWVQTRmyLzEUoUjzAc-qE6FL_F9rQz68wBkjJr6jX_Xt-VpdZvsodGMmtRioNBywKkow
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-policy-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/1822662/how-to-set-up-alerts-for-the-creation-and-updating
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-alert-for-create-policy-assignment-events.html
- https://support.icompaas.com/support/solutions/articles/62000234040-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution-automated-
---

# azure-security-policy-update-unalerted: Azure Update Security Policy Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tkgYDy32Q8NyAx_zSEb0u_NuvvFx9IBeE0WS4CuwIqRKBdZf7OHCQQTWjCrh3ITWVQTRmyLzEUoUjzAc-qE6FL_F9rQz68wBkjJr6jX_Xt-VpdZvsodGMmtRioNBywKkow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is used to detect "Update Security Policy" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the required alert condition is 'Whenever the Security Activity Log "Update security policy (Microsoft.Security/policies)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-security-policy-update-unalerted
info:
  name: Azure Update Security Policy Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is used to detect "Update Security Policy" events within your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the required alert condition is 'Whenever the Security Activity Log "Update security policy (Microsoft.Security/policies)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Without proper alert rules configured for monitoring "Update Security Policy" events, unauthorized or unanticipated policy changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Update Security Policy" events by setting the alert condition to "Microsoft.Security/policies/write" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,security,azure-cloud-config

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
          - "Microsoft.Security/policies/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Update Security Policy events"'
# digest: 4a0a0047304502207c789aba4d4ba1e85c5c83d88d5abe78a52eb3517ecbb337007aeddaacad75fb022100bdbcb9e2f3d35ce6d870d1a602c5c690366c1f6905e38a7bb2e248873483ea53:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-security-policy-update-unalerted-azure-update-security-policy-alert-not-configured.yaml`](../../pocs/2025/2025_azure-security-policy-update-unalerted-azure-update-security-policy-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-security-policy-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/1822662/how-to-set-up-alerts-for-the-creation-and-updating
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-alert-for-create-policy-assignment-events.html
- https://support.icompaas.com/support/solutions/articles/62000234040-ensure-that-activity-log-alert-exists-for-create-or-update-security-solution-automated-
