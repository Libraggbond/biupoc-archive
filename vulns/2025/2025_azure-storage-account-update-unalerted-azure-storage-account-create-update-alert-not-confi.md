---
title: 'azure-storage-account-update-unalerted: Azure Storage Account Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage Account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-storage-account-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/9IKMmqmmZnDY4HpY2kKkq5K74OqnblpfovmpkhrRt2Q-8i2w7oEnl9h6HyfT1e5jfB0v8t6cbwVuTgBfg-QhVUi92zmda6TvM4hjRW4GuqTrV_QXeDWvwXIyxByg9TO5Ufwnk1o
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-storage-account-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-create-new-alert-rule
- https://www.binadox.com/blog/binadox-article-create-storage-account-alert/
- https://learn.microsoft.com/en-us/rest/api/storagerp/storage-accounts/update
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/alerts-azure-storage
---

# azure-storage-account-update-unalerted: Azure Storage Account Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9IKMmqmmZnDY4HpY2kKkq5K74OqnblpfovmpkhrRt2Q-8i2w7oEnl9h6HyfT1e5jfB0v8t6cbwVuTgBfg-QhVUi92zmda6TvM4hjRW4GuqTrV_QXeDWvwXIyxByg9TO5Ufwnk1o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage Account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create/Update Storage Account" events are triggered in your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is `Whenever the Activity Log has an event with Category="Administrative", Signal name="Create/Update Storage Account (Microsoft.Storage/storageAccounts)"`.

## PoC

```yaml
id: azure-storage-account-update-unalerted
info:
  name: Azure Storage Account Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create/Update Storage Account" events are triggered in your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is `Whenever the Activity Log has an event with Category="Administrative", Signal name="Create/Update Storage Account (Microsoft.Storage/storageAccounts)"`.
  impact: |
    Without proper alert rules configured for monitoring "Create or Update Storage Account" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Create or Update Storage Account" events by setting the alert condition to "Microsoft.Storage/storageAccounts/write" and ensuring that an action group is attached to manage notifications.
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
          - "Microsoft.Storage/storageAccounts/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update Storage Account events"'
# digest: 4a0a00473045022100e632af3e94fe6c03fba36b2a2fe47e4c4f0a77fd017682bcc2868404f810944002207fb5756547e7c272a76c77c684b2c3f6c35a4b95b153a63976d99aebf25d7e02:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-account-update-unalerted-azure-storage-account-create-update-alert-not-confi.yaml`](../../pocs/2025/2025_azure-storage-account-update-unalerted-azure-storage-account-create-update-alert-not-confi.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-storage-account-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-create-new-alert-rule
- https://www.binadox.com/blog/binadox-article-create-storage-account-alert/
- https://learn.microsoft.com/en-us/rest/api/storagerp/storage-accounts/update
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/alerts-azure-storage
