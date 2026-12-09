---
title: 'azure-vmss-load-balancer-unassociated: Azure VMSS Load Balancer Unassociated'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure VMSS Load Balancer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-load-balancer-unassociated.yaml
biupoc_url: https://poc.biu.life/ti/5oQhoDiQZA3dg-vL4TzbZk__UNolIB-NDjF6mbnZ5fT7iky8SxYhJkTSw9YmDUTxBiIH-H1Hy_qvF-DgyuDanzllaVfhcdH8pVuI02UbOFBroUQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-load-balancer-unassociated.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/6795/cant-remove-non-existent-load-balancer-from-vmss-n
- https://github.com/Azure/vm-scale-sets/issues/53
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-standard-virtual-machine-scale-sets
- https://learn.microsoft.com/en-us/answers/questions/871490/create-a-virtual-machine-scale-set-without-load-ba
- https://stackoverflow.com/questions/69528958/azure-vm-scale-set-not-accessible-through-azure-load-balancer
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-automatic-instance-repairs
---

# azure-vmss-load-balancer-unassociated: Azure VMSS Load Balancer Unassociated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5oQhoDiQZA3dg-vL4TzbZk__UNolIB-NDjF6mbnZ5fT7iky8SxYhJkTSw9YmDUTxBiIH-H1Hy_qvF-DgyuDanzllaVfhcdH8pVuI02UbOFBroUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure VMSS Load Balancer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that each Microsoft Azure virtual machine scale set is integrated with a load balancer in order to distribute incoming traffic among healthy virtual machine instances running within the scale set. Azure load balancer is a layer 4 load balancer that provides low latency, high throughput, and scales up to millions of flows for all TCP and UDP web applications.

## PoC

```yaml
id: azure-vmss-load-balancer-unassociated
info:
  name: Azure VMSS Load Balancer Unassociated
  author: princechaddha
  severity: medium
  description: |
    Ensure that each Microsoft Azure virtual machine scale set is integrated with a load balancer in order to distribute incoming traffic among healthy virtual machine instances running within the scale set. Azure load balancer is a layer 4 load balancer that provides low latency, high throughput, and scales up to millions of flows for all TCP and UDP web applications.
  impact: |
    Virtual machine scale sets without associated load balancers may experience uneven traffic distribution and potential bottlenecks, affecting performance and reliability.
  remediation: |
    Ensure each Azure virtual machine scale set is integrated with a load balancer to distribute incoming traffic effectively among instances.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-load-balancer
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
      az vmss show --name "$name" --resource-group "$resourceGroup" --query 'virtualMachineProfile.networkProfile.networkInterfaceConfigurations[*].ipConfigurations[*].loadBalancerBackendAddressPools[*].id | []'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is not associated with a load balancer"'
# digest: 4a0a00473045022031dff48a4dbd5c8b7b82ff855de9935b3af7a25fb08c79596f2b4b56f2d17a11022100d24fc1f6a399b268e3b6366990210974afe8c287781e2ae5dd97717f000d13f2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-load-balancer-unassociated-azure-vmss-load-balancer-unassociated.yaml`](../../pocs/2025/2025_azure-vmss-load-balancer-unassociated-azure-vmss-load-balancer-unassociated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-load-balancer-unassociated.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/answers/questions/6795/cant-remove-non-existent-load-balancer-from-vmss-n
- https://github.com/Azure/vm-scale-sets/issues/53
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-standard-virtual-machine-scale-sets
- https://learn.microsoft.com/en-us/answers/questions/871490/create-a-virtual-machine-scale-set-without-load-ba
- https://stackoverflow.com/questions/69528958/azure-vm-scale-set-not-accessible-through-azure-load-balancer
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-automatic-instance-repairs
