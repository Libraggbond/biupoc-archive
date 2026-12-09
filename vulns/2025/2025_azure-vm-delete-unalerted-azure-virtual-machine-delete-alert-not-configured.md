---
title: 'azure-vm-delete-unalerted: Azure Virtual Machine Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Virtual Machine
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/mM4e7xHTSMbHVYlHurFIovHqknjLsZKsQHSvCdub7_4XxfRQ65E82PieqcwIOyzbXcbSeYLMOI-wD5pNzKSJwgfgi2zoWt6htRoQob75OQEcnDh5g9zL6hbURu0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_alerts_for_vm_delete_events
- https://learn.microsoft.com/en-us/azure/virtual-machines/delete
- https://techcommunity.microsoft.com/discussions/azureobservability/create-azure-alert-for-deleted-virtual-machines-with-the-ip-address-for-each-vm-/3956056
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-virtual-machine.html
---

# azure-vm-delete-unalerted: Azure Virtual Machine Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mM4e7xHTSMbHVYlHurFIovHqknjLsZKsQHSvCdub7_4XxfRQ65E82PieqcwIOyzbXcbSeYLMOI-wD5pNzKSJwgfgi2zoWt6htRoQob75OQEcnDh5g9zL6hbURu0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Virtual Machine
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Virtual Machine" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is `Whenever the Administrative Activity Log "Delete Virtual Machine (Microsoft.Compute/virtualMachines)" has "any" Event level, with "any" Status and Event initiated by "any"`.

## PoC

```yaml
id: azure-vm-delete-unalerted
info:
  name: Azure Virtual Machine Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Virtual Machine" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is `Whenever the Administrative Activity Log "Delete Virtual Machine (Microsoft.Compute/virtualMachines)" has "any" Event level, with "any" Status and Event initiated by "any"`.
  impact: |
    Not having alerts for "Delete Virtual Machine" events can allow unauthorized deletions to go unnoticed, posing significant risks to operational continuity and data integrity.
  remediation: |
    Configure activity log alerts to fire on "Delete Virtual Machine" events by setting the alert condition to "Microsoft.Compute/virtualMachines/delete" and ensure that notifications are managed by an attached action group.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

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
          - "Microsoft.Compute/virtualMachines/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Virtual Machine events"'
# digest: 4b0a00483046022100c98471571023cd89a76cbb25a87df7f400e07e89448385240e7db1f45acaaf1b022100cc6c11fec30faeb1cfc2e61f93f4d46cac0f74a3ac0902f8227dcc158ce8fa8c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-delete-unalerted-azure-virtual-machine-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-vm-delete-unalerted-azure-virtual-machine-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://cloudanix.com/docs/azure/audit/azuremonitoraudit/rules/azure_audit_monitor_alerts_for_vm_delete_events
- https://learn.microsoft.com/en-us/azure/virtual-machines/delete
- https://techcommunity.microsoft.com/discussions/azureobservability/create-azure-alert-for-deleted-virtual-machines-with-the-ip-address-for-each-vm-/3956056
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-virtual-machine.html
