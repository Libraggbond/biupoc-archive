---
title: 'azure-vmss-auto-os-upgrade-missing: Azure VMSS Automatic OS Upgrade Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VMSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-auto-os-upgrade-missing.yaml
biupoc_url: https://poc.biu.life/ti/8VjQkVe0OWOkeXEhV9rGPi5rSI273imq3-EqbKnyWG8AgS7u-CHsF1-oE8beNugncjtWTlwE4CZfsRtOmljOpK_nqerC2l79vtB5uwHKKfm1e9Hw0n5TJI9uCou9Urll
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-automatic-upgrade
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-automatic-os-image-upgrades-on-azure-vm-scale-sets/view
- https://learn.microsoft.com/en-us/answers/questions/1304128/enableautomaticosupgrade-on-existing-vmss
- https://github.com/Azure/vm-scale-sets/issues/68
- https://learn.microsoft.com/en-my/answers/questions/5695881/automatic-os-upgrade-operations-are-not-supported
- https://www.azadvertizer.net/azpolicyadvertizer/8979aa44-e880-4b3f-b0f5-6f6ab4a8b93a.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-automatic-os-upgrades.html
---

# azure-vmss-auto-os-upgrade-missing: Azure VMSS Automatic OS Upgrade Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8VjQkVe0OWOkeXEhV9rGPi5rSI273imq3-EqbKnyWG8AgS7u-CHsF1-oE8beNugncjtWTlwE4CZfsRtOmljOpK_nqerC2l79vtB5uwHKKfm1e9Hw0n5TJI9uCou9Urll) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VMSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that operating system (OS) upgrades are automatically applied to your Microsoft Azure virtual machine scale sets when a newer version of the OS image is released by the image publishers. Automatic OS Upgrades feature supports both Windows and Linux images, and can be enabled for all virtual machine sizes. An automatic OS upgrade works by replacing the boot (OS) disk of a virtual machine instance running within a scale set with a new disk created using the latest image version available. Any configured extensions and custom data scripts are run on the OS disk, while persisted data disks are retained. To minimize the application downtime, the upgrades take place in multiple batches, with a maximum of 20% of the scale set upgrading at any time.

## PoC

```yaml
id: azure-vmss-auto-os-upgrade-missing
info:
  name: Azure VMSS Automatic OS Upgrade Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that operating system (OS) upgrades are automatically applied to your Microsoft Azure virtual machine scale sets when a newer version of the OS image is released by the image publishers. Automatic OS Upgrades feature supports both Windows and Linux images, and can be enabled for all virtual machine sizes. An automatic OS upgrade works by replacing the boot (OS) disk of a virtual machine instance running within a scale set with a new disk created using the latest image version available. Any configured extensions and custom data scripts are run on the OS disk, while persisted data disks are retained. To minimize the application downtime, the upgrades take place in multiple batches, with a maximum of 20% of the scale set upgrading at any time.
  impact: |
    Failure to enable automatic OS upgrades can lead to outdated OS versions in use, which may lack critical security updates and features, increasing the risk of security vulnerabilities and operational inefficiencies.
  remediation: |
    Enable automatic OS upgrades in Azure VMSS settings to ensure all instances are updated automatically with the latest OS image version, thereby improving security and reducing manual maintenance overhead.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-automatic-upgrade
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let VmssData of iterate(template.vmssList)) {
    VmssData = JSON.parse(VmssData);
    set("name", VmssData.Name);
    set("resourceGroup", VmssData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az vmss list --output json --query '[*].{"Name":name,"ResourceGroup":resourceGroup}'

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
      az vmss show --name "$name" --resource-group "$resourceGroup" --query '{"AutomaticOsUpgrades": upgradePolicy.automaticOsUpgradePolicy.enableAutomaticOsUpgrade}'

    matchers:
      - type: word
        words:
          - '"AutomaticOsUpgrades": null'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have automatic OS upgrades enabled"'
# digest: 4a0a00473045022100c5c3a5b62f31ac5b09be77f90088d3291586a67222aa8a98013b4655ed846984022006f60b0eb15933eb244044ca998402089b60454ebbe0ebeb8b1fdd8800af6dd2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-auto-os-upgrade-missing-azure-vmss-automatic-os-upgrade-not-enabled.yaml`](../../pocs/2025/2025_azure-vmss-auto-os-upgrade-missing-azure-vmss-automatic-os-upgrade-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-auto-os-upgrade-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-automatic-upgrade
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-automatic-os-image-upgrades-on-azure-vm-scale-sets/view
- https://learn.microsoft.com/en-us/answers/questions/1304128/enableautomaticosupgrade-on-existing-vmss
- https://github.com/Azure/vm-scale-sets/issues/68
- https://learn.microsoft.com/en-my/answers/questions/5695881/automatic-os-upgrade-operations-are-not-supported
- https://www.azadvertizer.net/azpolicyadvertizer/8979aa44-e880-4b3f-b0f5-6f6ab4a8b93a.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/enable-automatic-os-upgrades.html
