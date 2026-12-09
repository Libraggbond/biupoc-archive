---
title: 'azure-lb-unused: Azure Unused Load Balancer Check'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Azure Load Balancer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-lb-unused.yaml
biupoc_url: https://poc.biu.life/ti/f4gz9Eq1fa6Rjc0KY9zceVUxgCZicjLnYsZx3Ad1eHY8i3uF-IQ0IlzlPvq3FTrmBsUor1B4d9HRM2JntvKwkFXRWQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-lb-unused.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/unused-load-balancers.html
- https://www.binadox.com/blog/binadox-article-unused-load-balancers/
- https://medium.com/relay-sh/how-to-automatically-delete-unused-azure-load-balancers-cae224289e4d
- https://github.com/azure-scavengers/Azure-Unused-Orphan-CostOptimization
---

# azure-lb-unused: Azure Unused Load Balancer Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f4gz9Eq1fa6Rjc0KY9zceVUxgCZicjLnYsZx3Ad1eHY8i3uF-IQ0IlzlPvq3FTrmBsUor1B4d9HRM2JntvKwkFXRWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Azure Load Balancer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any unused load balancers available within your Azure cloud account and delete them in order to eliminate unnecessary costs and meet compliance requirements when it comes to cloud resource management. A Microsoft Azure load balancer is considered unused when it doesn't have any associated backend pool instances. The backend pool instances can be individual virtual machines or instances running within a virtual machine scale set.

## PoC

```yaml
id: azure-lb-unused
info:
  name: Azure Unused Load Balancer Check
  author: princechaddha
  severity: low
  description: |
    Identify any unused load balancers available within your Azure cloud account and delete them in order to eliminate unnecessary costs and meet compliance requirements when it comes to cloud resource management. A Microsoft Azure load balancer is considered unused when it doesn't have any associated backend pool instances. The backend pool instances can be individual virtual machines or instances running within a virtual machine scale set.
  impact: |
    Unused load balancers incur unnecessary costs and complicate compliance and resource management.
  remediation: |
    Review and remove unused load balancers that do not have any backend pool instances.
  reference:
    - https://docs.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
  tags: cloud,devops,azure,microsoft,load-balancer,azure-cloud-config

flow: |
  code(1);
  for (let BalancerData of iterate(template.balancerList)) {
    BalancerData = JSON.parse(BalancerData);
    set("name", BalancerData.Name);
    set("resourceGroup", BalancerData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network lb list --output json --query '[*].{"Name":name,"ResourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: balancerList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az network lb show --name "$name" --resource-group "$resourceGroup" --query 'backendAddressPools[*].backendIpConfigurations[*].id | []'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " is unused with no backend instances"'
# digest: 4b0a00483046022100b084bc3aa0d79ddd8a9228798e3b239f1a4145b6b60c1bb746c6821e54cee33e022100a1b4903c7713b06588433dce86368992642e21b41e7a5c9e6335970523fb03f6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-lb-unused-azure-unused-load-balancer-check.yaml`](../../pocs/2025/2025_azure-lb-unused-azure-unused-load-balancer-check.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/virtualmachines/azure-lb-unused.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/VirtualMachines/unused-load-balancers.html
- https://www.binadox.com/blog/binadox-article-unused-load-balancers/
- https://medium.com/relay-sh/how-to-automatically-delete-unused-azure-load-balancers-cae224289e4d
- https://github.com/azure-scavengers/Azure-Unused-Orphan-CostOptimization
