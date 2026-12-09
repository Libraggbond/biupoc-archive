---
title: 'azure-vmss-public-ip-disabled: Azure VMSS Public IP Not Assigned'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure VMSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-public-ip-disabled.yaml
biupoc_url: https://poc.biu.life/ti/4DjwVzxwtQ-4nR_3YmWz1RJLdhD9ifVa9VWzOKfmyBwJPO1VpUcQU5Hmr8AJO07aupqy_G4vHMciUf_WjG-Es_1WDVVaM4wbAi-1_5sXmcdavQ
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/scale-set-without-public-ips.html
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-networking
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://stackoverflow.com/questions/63123528/azure-vmss-without-a-public-ip
- https://learn.microsoft.com/en-us/answers/questions/1923336/disable-public-ip-for-vmss-on-private-aks-cluster
- https://www.reddit.com/r/sysadmin/comments/1hk9oxk/azure_vmss_public_ips/
- https://serverfault.com/questions/1049434/add-public-ip-to-azure-scale-set-vm
- https://github.com/Azure/azure-cli/issues/20769
- https://stackoverflow.com/questions/65016471/is-it-possible-to-assign-public-static-ips-to-individual-vms-in-azure-vmss
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-vmss-public-ip-disabled: Azure VMSS Public IP Not Assigned

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4DjwVzxwtQ-4nR_3YmWz1RJLdhD9ifVa9VWzOKfmyBwJPO1VpUcQU5Hmr8AJO07aupqy_G4vHMciUf_WjG-Es_1WDVVaM4wbAi-1_5sXmcdavQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure VMSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that instances running within your Microsoft Azure virtual machine scale set (VMSS) are not configured with public IP addresses. Assigning public IP addresses to individual VMSS instances increases attack surface, making it harder to manage and secure the environment.

## PoC

```yaml
id: azure-vmss-public-ip-disabled
info:
  name: Azure VMSS Public IP Not Assigned
  author: princechaddha
  severity: high
  description: |
    Ensure that instances running within your Microsoft Azure virtual machine scale set (VMSS) are not configured with public IP addresses. Assigning public IP addresses to individual VMSS instances increases attack surface, making it harder to manage and secure the environment.
  impact: |
    Instances with public IP addresses are more exposed to potential external attacks, increasing the security risks for the Azure environment.
  remediation: |
    Configure your VMSS to disable public IP address assignments to its instances. Ensure that all networking is handled through internal networking resources.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-networking
  tags: cloud,devops,azure,microsoft,vmss,azure-cloud-config

flow: |
  code(1);
  for (let InstanceData of iterate(template.vmssList)) {
    InstanceData = JSON.parse(InstanceData);
    set("name", InstanceData.name);
    set("resourceGroup", InstanceData.resourceGroup);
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
      az vmss list-instance-public-ips --name "$name" --resource-group "$resourceGroup" --query '[*].ipAddress'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has no public IP addresses assigned."'
# digest: 490a0046304402206b96b21dc27c7dfe5eebf58b511350ae8d9c6d7c1091eb664c2526f3a2d3a999022057a9332686f5a9e5c27ad8493b860e866229e0d43c0898498e8912a9fd9ababc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vmss-public-ip-disabled-azure-vmss-public-ip-not-assigned.yaml`](../../pocs/2025/2025_azure-vmss-public-ip-disabled-azure-vmss-public-ip-not-assigned.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-vmss-public-ip-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/scale-set-without-public-ips.html
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/virtual-machine-scale-sets-networking
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://stackoverflow.com/questions/63123528/azure-vmss-without-a-public-ip
- https://learn.microsoft.com/en-us/answers/questions/1923336/disable-public-ip-for-vmss-on-private-aks-cluster
- https://www.reddit.com/r/sysadmin/comments/1hk9oxk/azure_vmss_public_ips/
- https://serverfault.com/questions/1049434/add-public-ip-to-azure-scale-set-vm
- https://github.com/Azure/azure-cli/issues/20769
- https://stackoverflow.com/questions/65016471/is-it-possible-to-assign-public-static-ips-to-individual-vms-in-azure-vmss
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
