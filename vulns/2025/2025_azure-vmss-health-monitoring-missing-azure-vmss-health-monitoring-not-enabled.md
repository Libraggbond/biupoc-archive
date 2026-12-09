---
title: 'azure-vmss-health-monitoring-missing: Azure VMSS Health Monitoring Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-vmss-health-monitoring-missing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-health-monitoring-missing.yaml
biupoc_url: https://poc.biu.life/ti/OIc7LzRyYHU2V7PhUrm9ygOPRVgOTXtl52Vmm1yOx-iUIQw5xhj6ZojIOxCK-g6nw4RRWphdCbzMV49CigSzrqXItUUzg1Zw-5BJOSBKyDiUzvG5AfYF8g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-health-monitoring-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-health-extension
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/tutorial-scale-set-enable-monitoring
- https://learn.microsoft.com/en-us/azure/virtual-machines/extensions/health-extension
- https://cloud-kb.sentinelone.com/scale-sets-health-monitoring-disabled
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.VMSS.AutoInstanceRepairs/
---

# azure-vmss-health-monitoring-missing: Azure VMSS Health Monitoring Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OIc7LzRyYHU2V7PhUrm9ygOPRVgOTXtl52Vmm1yOx-iUIQw5xhj6ZojIOxCK-g6nw4RRWphdCbzMV49CigSzrqXItUUzg1Zw-5BJOSBKyDiUzvG5AfYF8g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-vmss-health-monitoring-missing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Monitor Application Health feature is enabled for all the instances running within your Azure virtual machine scale set. Health monitoring via Application Health extension is required for OS upgrades and automatic instance repairs. The Azure Application Health extension reports on the application health from inside the virtual machine scale set instances. You can configure the health extension to probe on an application endpoint and update the status of the application on that instance. This status is checked by Microsoft Azure to determine whether the instance is eligible for upgrade or repair operations.

## PoC

```yaml
id: azure-vmss-health-monitoring-missing
info:
  name: Azure VMSS Health Monitoring Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Monitor Application Health feature is enabled for all the instances running within your Azure virtual machine scale set. Health monitoring via Application Health extension is required for OS upgrades and automatic instance repairs. The Azure Application Health extension reports on the application health from inside the virtual machine scale set instances. You can configure the health extension to probe on an application endpoint and update the status of the application on that instance. This status is checked by Microsoft Azure to determine whether the instance is eligible for upgrade or repair operations.
  impact: |
    Without enabling the Application Health extension, the VM instances may not be eligible for important OS upgrades or repairs, potentially leading to higher vulnerability and system instability.
  remediation: |
    Enable the Application Health extension in your Azure VMSS instances to ensure continuous health monitoring and eligibility for necessary upgrades and repairs.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-health-extension
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let VMSSData of iterate(template.vmssList)) {
    VMSSData = JSON.parse(VMSSData);
    set("name", VMSSData.name);
    set("resourceGroup", VMSSData.resourceGroup);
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
        name: vmssList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vmss show --name "$name" --resource-group "$resourceGroup" --query 'virtualMachineProfile.extensionProfile.extensions[*].name'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '['

      - type: word
        words:
          - 'ApplicationHealthLinux'
          - 'healthRepairExtension'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have health monitoring enabled"'
# digest: 4a0a0047304502210099fdefb7bb4678883edf03d7f72c77263ed6d9fa53a688e4293f730b3ea4052802203160466184b179839207d6f030efc907a867bc433026e04e590641ad40eb72d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-health-monitoring-missing-azure-vmss-health-monitoring-not-enabled.yaml`](../../pocs/2025/2025_azure-vmss-health-monitoring-missing-azure-vmss-health-monitoring-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-health-monitoring-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-health-extension
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/tutorial-scale-set-enable-monitoring
- https://learn.microsoft.com/en-us/azure/virtual-machines/extensions/health-extension
- https://cloud-kb.sentinelone.com/scale-sets-health-monitoring-disabled
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.VMSS.AutoInstanceRepairs/
