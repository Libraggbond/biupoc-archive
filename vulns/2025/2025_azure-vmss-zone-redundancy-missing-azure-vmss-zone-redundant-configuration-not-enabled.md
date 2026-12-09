---
title: 'azure-vmss-zone-redundancy-missing: Azure VMSS Zone-Redundant Configuration Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VMSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-zone-redundancy-missing.yaml
biupoc_url: https://poc.biu.life/ti/qKJ2n2V1cd5Zo0NLHaOT56klG1hMtu-L9R5Bq-_K-gsyXqaLUNE3-Kj_AQDjh45lCaSFHCcmZTR-EWjZNzQAcTgNqSAC0pPzjHsCKSJEAZnMgFETZqnofzJu8mrJSMIXqt05p7dp
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-zone-redundancy-missing.yaml
- https://www.binadox.com/blog/binadox-article-zone-redundant-vm-scale-sets/
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-use-availability-zones
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/zone_redundant_vmss
- https://learn.microsoft.com/en-us/azure/virtual-machines/availability
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vmss-zone-redundancy-missing: Azure VMSS Zone-Redundant Configuration Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qKJ2n2V1cd5Zo0NLHaOT56klG1hMtu-L9R5Bq-_K-gsyXqaLUNE3-Kj_AQDjh45lCaSFHCcmZTR-EWjZNzQAcTgNqSAC0pPzjHsCKSJEAZnMgFETZqnofzJu8mrJSMIXqt05p7dp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VMSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Microsoft Azure virtual machine scale sets are using zone-redundant availability configurations instead of single-zone (zonal) configurations, to deploy and load balance virtual machines (VMs) across multiple Availability Zones (AZs) in order to protect the scale sets from datacenter-level failures.

## PoC

```yaml
id: azure-vmss-zone-redundancy-missing
info:
  name: Azure VMSS Zone-Redundant Configuration Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that all your Microsoft Azure virtual machine scale sets are using zone-redundant availability configurations instead of single-zone (zonal) configurations, to deploy and load balance virtual machines (VMs) across multiple Availability Zones (AZs) in order to protect the scale sets from datacenter-level failures.
  impact: |
    Using single-zone configurations can lead to potential datacenter-level outages affecting your services' availability and reliability.
  remediation: |
    Configure your VMSS to use zone-redundant availability configurations to ensure high availability and fault tolerance across multiple data centers.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-design-overview
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let ScaleSetData of iterate(template.scaleSetList)) {
    ScaleSetData = JSON.parse(ScaleSetData);
    set("name", ScaleSetData.name);
    set("resourceGroup", ScaleSetData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vmss list --output json --query '[*].{"name":name,"resourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: scaleSetList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vmss show --name "$name" --resource-group "$resourceGroup" --query 'zones' --output json

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '[]'

      - type: word
        negative: true
        words:
          - "1"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is not using a zone-redundant configuration"'
# digest: 4a0a00473045022100c8eb9d4ccbc1f710589e2a6b684d83d0a14bbdd4fb4306bb57b7717ce595c672022000bd27a2dbc18d1df9303350208bd424040e64c4f854bb9647fd885efd09e78f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-zone-redundancy-missing-azure-vmss-zone-redundant-configuration-not-enabled.yaml`](../../pocs/2025/2025_azure-vmss-zone-redundancy-missing-azure-vmss-zone-redundant-configuration-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-zone-redundancy-missing.yaml
- https://www.binadox.com/blog/binadox-article-zone-redundant-vm-scale-sets/
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-use-availability-zones
- https://cloudanix.com/docs/azure/audit/azurecomputeaudit/rules/zone_redundant_vmss
- https://learn.microsoft.com/en-us/azure/virtual-machines/availability
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
