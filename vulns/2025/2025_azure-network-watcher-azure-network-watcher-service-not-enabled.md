---
title: 'azure-network-watcher: Azure Network Watcher Service Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Network Watcher
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-network-watcher.yaml
biupoc_url: https://poc.biu.life/ti/zUIjuAynMdJHpsprhvcm_YBDHQhAgUomidLocfJqav7ZeL4KEacJCo8ZN5YBxN1v37IowDZ4dLaGtVTkBtPAb1WvFwJdUaL72II_Ug
references:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-create
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/enable-network-watcher.html
- https://www.azadvertizer.net/azpolicyadvertizer/b6e2945c-0b7b-40f5-9233-7a5323b5cdc6.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/answers/questions/147292/azure-network-watcher-resources-not-visible-while
- https://docs.azure.cn/en-us/network-watcher/frequently-asked-questions
- https://cloudanix.com/docs/azure/audit/azurenetworkaudit/rules/azure_audit_networksecurity_network_watchers_not_provisioned
- https://support.icompaas.com/support/solutions/articles/62000234072-ensure-that-network-watcher-is-enabled-for-azure-regions-that-are-in-use-automated-
---

# azure-network-watcher: Azure Network Watcher Service Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zUIjuAynMdJHpsprhvcm_YBDHQhAgUomidLocfJqav7ZeL4KEacJCo8ZN5YBxN1v37IowDZ4dLaGtVTkBtPAb1WvFwJdUaL72II_Ug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Network Watcher
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Network Watcher service is enabled for all regions in your Microsoft Azure subscription to help monitor and diagnose conditions at the network level.

## PoC

```yaml
id: azure-network-watcher
info:
  name: Azure Network Watcher Service Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Azure Network Watcher service is enabled for all regions in your Microsoft Azure subscription to help monitor and diagnose conditions at the network level.
  impact: |
    Not having Azure Network Watcher enabled can prevent effective monitoring and diagnosing of network conditions, increasing the risk of network failures going undetected.
  remediation: |
    Enable Azure Network Watcher in all regions of your Microsoft Azure subscription. Refer to Azure documentation on how to enable and manage Azure Network Watcher.
  reference:
    - https://docs.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
  tags: cloud,devops,azure,microsoft,network-watcher,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network watcher list --query '[*].{"location":location,"provisioningState":provisioningState,"resourceGroup":resourceGroup}' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"Azure Network Watcher is not enabled in all locations."'
# digest: 4b0a00483046022100b1bf9d1c734788d9531b9e0c5fecda0f147f01dc1646bc0e54ca059c866ad9b90221009991748f37923a08d5536665033279d67912a154055e2b2646b888c74b20b9d9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-network-watcher-azure-network-watcher-service-not-enabled.yaml`](../../pocs/2025/2025_azure-network-watcher-azure-network-watcher-service-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-network-watcher.yaml
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-create
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/enable-network-watcher.html
- https://www.azadvertizer.net/azpolicyadvertizer/b6e2945c-0b7b-40f5-9233-7a5323b5cdc6.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/answers/questions/147292/azure-network-watcher-resources-not-visible-while
- https://docs.azure.cn/en-us/network-watcher/frequently-asked-questions
- https://cloudanix.com/docs/azure/audit/azurenetworkaudit/rules/azure_audit_networksecurity_network_watchers_not_provisioned
- https://support.icompaas.com/support/solutions/articles/62000234072-ensure-that-network-watcher-is-enabled-for-azure-regions-that-are-in-use-automated-
