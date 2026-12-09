---
title: 'azure-aks-api-unrestricted: Azure AKS API Server Access Unrestricted'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-aks-api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-api-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/qNWVLGT0t15eC984UMsCncuWaUYRUvrTKL2APaPNh7nMpDEmnjY0ao-fGfFhhxSiJ4ys7VK-ZKfc2G4PMGlZJYYdOdrS_XGN9r3cRf863f_y
references:
- https://sourcery.ai/vulnerabilities/ckv-azure-6-aks-api-server-unrestricted
- https://learn.microsoft.com/en-us/azure/architecture/security/access-azure-kubernetes-service-cluster-api-server
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-kubernetes-policies/bc-azr-kubernetes-3
- https://medium.com/@sadi.zane/why-your-aks-api-server-should-stay-private-and-how-to-achieve-it-f2ef9adc046c
- https://www.azadvertizer.net/azpolicyadvertizer/kubernetesservice_append-aks-api-ip-restrictions.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-aks-api-server-authorized-ip-ranges-for-secure-cluster-access/view
- https://learn.microsoft.com/en-us/azure/aks/api-server-vnet-integration
- https://www.danielstechblog.io/secure-kubernetes-api-server-access-in-azure-kubernetes-service/
---

# azure-aks-api-unrestricted: Azure AKS API Server Access Unrestricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qNWVLGT0t15eC984UMsCncuWaUYRUvrTKL2APaPNh7nMpDEmnjY0ao-fGfFhhxSiJ4ys7VK-ZKfc2G4PMGlZJYYdOdrS_XGN9r3cRf863f_y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-aks-api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Kubernetes Service (AKS) clusters are configured to use the API Server Authorized IP Address Ranges feature in order to limit which IP addresses and CIDRs can access the Kubernetes control plane.

## PoC

```yaml
id: azure-aks-api-unrestricted
info:
  name: Azure AKS API Server Access Unrestricted
  author: princechaddha
  severity: high
  description: |
    Ensure that Azure Kubernetes Service (AKS) clusters are configured to use the API Server Authorized IP Address Ranges feature in order to limit which IP addresses and CIDRs can access the Kubernetes control plane.
  impact: |
    Without API Server Authorized IP Address Ranges configured, unauthorized IP addresses may access the Kubernetes API Server, leading to potential security vulnerabilities.
  remediation: |
    Configure the AKS clusters to use API Server Authorized IP Address Ranges by setting the appropriate IP ranges in the AKS configuration to ensure that only authorized IPs have access to the Kubernetes control plane.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/api-server-authorized-ip-ranges
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let ClusterData of iterate(template.clusterList)) {
    ClusterData = JSON.parse(ClusterData);
    set("name", ClusterData.name);
    set("resourceGroup", ClusterData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az aks list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: clusterList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'apiServerAccessProfile.authorizedIpRanges'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have authorized IP ranges configured for AKS API server access"'
# digest: 490a0046304402203425f609630423dfe823025a59f934a3dfff8f6048c274f9a6f3eb1fc46a1cc602204fa325bb994ee112939c54c963e5203540d6ce3d3cc3362ca192d169f124d0cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-api-unrestricted-azure-aks-api-server-access-unrestricted.yaml`](../../pocs/2025/2025_azure-aks-api-unrestricted-azure-aks-api-server-access-unrestricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-api-unrestricted.yaml
- https://sourcery.ai/vulnerabilities/ckv-azure-6-aks-api-server-unrestricted
- https://learn.microsoft.com/en-us/azure/architecture/security/access-azure-kubernetes-service-cluster-api-server
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-kubernetes-policies/bc-azr-kubernetes-3
- https://medium.com/@sadi.zane/why-your-aks-api-server-should-stay-private-and-how-to-achieve-it-f2ef9adc046c
- https://www.azadvertizer.net/azpolicyadvertizer/kubernetesservice_append-aks-api-ip-restrictions.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-aks-api-server-authorized-ip-ranges-for-secure-cluster-access/view
- https://learn.microsoft.com/en-us/azure/aks/api-server-vnet-integration
- https://www.danielstechblog.io/secure-kubernetes-api-server-access-in-azure-kubernetes-service/
