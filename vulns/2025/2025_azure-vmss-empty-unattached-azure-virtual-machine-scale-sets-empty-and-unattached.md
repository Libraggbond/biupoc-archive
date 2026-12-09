---
title: 'azure-vmss-empty-unattached: Azure Virtual Machine Scale Sets Empty and Unattached'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Azure Virtual Machine Scale Sets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-empty-unattached.yaml
biupoc_url: https://poc.biu.life/ti/Xx1uL5rbYvFKbqVdYREhwShPQW_JXaKia2_sTbA3q1Vo2qhJnsKhSzrvqz3oZV7SYGJPwhDw2C8PL9RP-tjvshXHtSQyHGdWiHpBbZ-Sxec5vBF3hQe081CGFPQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-empty-unattached.yaml
- https://www.binadox.com/blog/binadox-article-empty-vm-scale-sets/
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/find-unattached-disks
- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-find-unattached-portal
---

# azure-vmss-empty-unattached: Azure Virtual Machine Scale Sets Empty and Unattached

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xx1uL5rbYvFKbqVdYREhwShPQW_JXaKia2_sTbA3q1Vo2qhJnsKhSzrvqz3oZV7SYGJPwhDw2C8PL9RP-tjvshXHtSQyHGdWiHpBbZ-Sxec5vBF3hQe081CGFPQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Azure Virtual Machine Scale Sets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any empty virtual machine scale sets available within your Microsoft Azure cloud account and delete them in order to eliminate unnecessary costs and meet compliance requirements when it comes to unused resources. A Microsoft Azure virtual machine scale set is considered empty when it doesn't have any VM instances attached anymore and is no longer associated with a load balancer.

## PoC

```yaml
id: azure-vmss-empty-unattached
info:
  name: Azure Virtual Machine Scale Sets Empty and Unattached
  author: princechaddha
  severity: low
  description: |
    Identify any empty virtual machine scale sets available within your Microsoft Azure cloud account and delete them in order to eliminate unnecessary costs and meet compliance requirements when it comes to unused resources. A Microsoft Azure virtual machine scale set is considered empty when it doesn't have any VM instances attached anymore and is no longer associated with a load balancer.
  impact: |
    Maintaining empty VM scale sets can incur unnecessary costs and occupy valuable resources that could be utilized elsewhere.
  remediation: |
    Regularly check and remove any VM scale sets that do not contain any VM instances and are not associated with any load balancers.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let ScaleSetData of iterate(template.scaleSetList)) {
    ScaleSetData = JSON.parse(ScaleSetData);
    set("name", ScaleSetData.Name);
    set("resourceGroup", ScaleSetData.ResourceGroup);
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
        name: scaleSetList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az vmss list-instances --name "$name" --resource-group "$resourceGroup" --query '[*].id'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is empty and unattached"'
# digest: 490a0046304402201a6b82832b21c4c94f90e700eeabe4850840f42aa47e6cd7f23e7655f6b6e54e02202b637ce0ab6f5c2de0d55f682529e4a29c7aaa1e5ce5bf9876e6b524bee80914:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-empty-unattached-azure-virtual-machine-scale-sets-empty-and-unattached.yaml`](../../pocs/2025/2025_azure-vmss-empty-unattached-azure-virtual-machine-scale-sets-empty-and-unattached.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-empty-unattached.yaml
- https://www.binadox.com/blog/binadox-article-empty-vm-scale-sets/
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/find-unattached-disks
- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-find-unattached-portal
