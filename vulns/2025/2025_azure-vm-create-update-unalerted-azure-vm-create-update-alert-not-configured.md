---
title: 'azure-vm-create-update-unalerted: Azure VM Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-create-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/JFPrhayjGlCNx7WKC3r6IvvZOsWMtCfOaCeIqcIbgdX_jEm0HXICYuz6uwgoI1tkx48__jauzSx054w9Xhym7MMOg_UWMVMcHW0GXU9HicOzMI8TyOg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-create-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-virtual-machine.html
---

# azure-vm-create-update-unalerted: Azure VM Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JFPrhayjGlCNx7WKC3r6IvvZOsWMtCfOaCeIqcIbgdX_jEm0HXICYuz6uwgoI1tkx48__jauzSx054w9Xhym7MMOg_UWMVMcHW0GXU9HicOzMI8TyOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create Virtual Machine" or "Update Virtual Machine" events are triggered in your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. This rule is crucial as it monitors for any administrative activity log related to "Create or Update Virtual Machine".

## PoC

```yaml
id: azure-vm-create-update-unalerted
info:
  name: Azure VM Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create Virtual Machine" or "Update Virtual Machine" events are triggered in your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. This rule is crucial as it monitors for any administrative activity log related to "Create or Update Virtual Machine".
  impact: |
    Failing to monitor "Create or Update Virtual Machine" events could allow unauthorized or harmful modifications to go unnoticed, increasing security and operational risks.
  remediation: |
    Configure alert rules to fire on "Create or Update Virtual Machine" events by setting the alert condition to "Microsoft.Compute/virtualMachines/write" and ensuring that notifications are managed through an action group.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,virtual-machines,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("vm_id", AlertData);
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
      az monitor activity-log alert show --ids "$vm_id" --query 'condition'
    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Compute/virtualMachines/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'vm_id + " does not have the correct alert configuration for Create/Update Virtual Machine events"'
# digest: 4b0a004830460221009aab36fddf2299e80a883bcfabe93d955d379c32c5b9181b9ff4eb35de06acf6022100e11718b59790c24cf895e4acd86d688c6f70bec53bd0ee8c757f320dab8ec7d0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vm-create-update-unalerted-azure-vm-create-update-alert-not-configured.yaml`](../../pocs/2025/2025_azure-vm-create-update-unalerted-azure-vm-create-update-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-vm-create-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-virtual-machine.html
