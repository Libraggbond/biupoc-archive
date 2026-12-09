---
title: 'azure-key-vault-delete-unalerted: Azure Key Vault Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Key Vault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-key-vault-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/ELfLDQIK94W_JFmHJG2j4hRnKcxhNMVc59lyvcCE2KQGDDUvO3BZQQl6Sd4KUupXeB2srygKf7Jc4KY06lyA3fb9j0m8QMdceaH8yDYfhS2i_BGixiaaA7S7Vg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-key-vault-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.binadox.com/blog/binadox-article-delete-key-vault-alert-in-use/
- https://learn.microsoft.com/en-us/azure/key-vault/general/alert
- https://cloudanix.com/docs/azure/threats/azuresecurityservice/rules/microsoft.keyvault.vaults.keys.delete
- https://docs.datadoghq.com/security/default_rules/ka5-bad-7de/
---

# azure-key-vault-delete-unalerted: Azure Key Vault Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ELfLDQIK94W_JFmHJG2j4hRnKcxhNMVc59lyvcCE2KQGDDUvO3BZQQl6Sd4KUupXeB2srygKf7Jc4KY06lyA3fb9j0m8QMdceaH8yDYfhS2i_BGixiaaA7S7Vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Key Vault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Key Vault" event is triggered inside your Azure cloud account. An activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Key Vault (vaults)'".

## PoC

```yaml
id: azure-key-vault-delete-unalerted
info:
  name: Azure Key Vault Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Key Vault" event is triggered inside your Azure cloud account. An activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Key Vault (vaults)'".
  impact: |
    Without monitoring for "Delete Key Vault" events, unauthorized or unwanted deletions of key vaults might go unnoticed, leading to potential security and compliance risks.
  remediation: |
    Configure alert rules to monitor and notify whenever "Delete Key Vault" events occur by setting the alert condition to "Microsoft.KeyVault/vaults/delete" and attaching an action group to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,key-vault,azure-cloud-config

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
          - "Microsoft.KeyVault/vaults/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Key Vault events"'
# digest: 490a00463044022069abd9c1f38c3414a06f1da8aaca68079e4e853366046220557c17ed8f9d638702202fca92caea6a7f6cc147cba3a0a53f11ebd8430bd8c2c45234e1b6c01202db93:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-key-vault-delete-unalerted-azure-key-vault-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-key-vault-delete-unalerted-azure-key-vault-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-key-vault-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.binadox.com/blog/binadox-article-delete-key-vault-alert-in-use/
- https://learn.microsoft.com/en-us/azure/key-vault/general/alert
- https://cloudanix.com/docs/azure/threats/azuresecurityservice/rules/microsoft.keyvault.vaults.keys.delete
- https://docs.datadoghq.com/security/default_rules/ka5-bad-7de/
