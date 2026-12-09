---
title: 'azure-storage-account-delete-unalerted: Azure Storage Account Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage Account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-storage-account-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/mF1pmyNikegqCDfCF4UjlzuD4NNrcJaguWvsNdnLw1ustdZC3rdWMF2lOCycM4CoYSI943a6su8ukyw32bUJ-YYzVIkveQDgnjJa4lQ7k5w30FfK73KeEcU0D1Y0E2W5
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-storage-account-alert/
- https://docs.datadoghq.com/security/default_rules/op4-440-iu1/
- https://learn.microsoft.com/en-us/answers/questions/1287310/alert-when-soft-delete-is-removed-on-azure-storage
- https://www.azadvertizer.net/azpolicyadvertizer/Deploy_activitylog_StorageAccount_Delete.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-38
---

# azure-storage-account-delete-unalerted: Azure Storage Account Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mF1pmyNikegqCDfCF4UjlzuD4NNrcJaguWvsNdnLw1ustdZC3rdWMF2lOCycM4CoYSI943a6su8ukyw32bUJ-YYzVIkveQDgnjJa4lQ7k5w30FfK73KeEcU0D1Y0E2W5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage Account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Storage Account" event is triggered within your cloud account. An Azure activity log alert fires each time the event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Administrative Activity Log 'Delete Storage Account (Microsoft.Storage/storageAccounts)' has 'any' Event level, with 'any' status and event is initiated by 'any'".

## PoC

```yaml
id: azure-storage-account-delete-unalerted
info:
  name: Azure Storage Account Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Storage Account" event is triggered within your cloud account. An Azure activity log alert fires each time the event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Administrative Activity Log 'Delete Storage Account (Microsoft.Storage/storageAccounts)' has 'any' Event level, with 'any' status and event is initiated by 'any'".
  impact: |
    Failure to have alert rules for the deletion of storage accounts can allow malicious or accidental deletions to go unnoticed, potentially leading to data loss and security breaches.
  remediation: |
    Ensure alert rules are configured to fire on "Delete Storage Account" events by setting the alert condition to "Microsoft.Storage/storageAccounts/delete" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,storage-account,azure-cloud-config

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
          - "Microsoft.Storage/storageAccounts/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Storage Account events"'
# digest: 490a0046304402204edac876188f737e4e055235f08d97d514d111d88dd3d6204ba4c68196c56f3f022074b54a5ab0b3c8fbf57ecdc96d8863a6bf35f3e35c38393465c863bec482b542:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-account-delete-unalerted-azure-storage-account-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-storage-account-delete-unalerted-azure-storage-account-delete-alert-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-storage-account-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-storage-account-alert/
- https://docs.datadoghq.com/security/default_rules/op4-440-iu1/
- https://learn.microsoft.com/en-us/answers/questions/1287310/alert-when-soft-delete-is-removed-on-azure-storage
- https://www.azadvertizer.net/azpolicyadvertizer/Deploy_activitylog_StorageAccount_Delete.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-38
