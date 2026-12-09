---
title: 'azure-openai-private-endpoints-unconfigured: Azure OpenAI Service Instances Not Using Private Endpoints'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure OpenAI Private Endpoints Unconfigured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-private-endpoints-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/caZDiO-mPhFP9vg95-4bFd6Phr7Nv8NtntmMOw6Krt7G1w_oP_XAdt4gkKbzXnJsBVyIRGHIdw2IQgBh8nhy3VEHQJoDRnsDxhuB85Ku3DqkNh2v29MLxIqU06Zovh60Bsnn6KLTZYrVTqVWLGQ
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/use-private-endpoints.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-private-endpoints-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/network
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-openai-service-with-private-endpoints-for-network-isolation/view
- https://medium.com/@luiz.braz/using-azure-openai-in-a-secure-way-17b9e51cdcaa
---

# azure-openai-private-endpoints-unconfigured: Azure OpenAI Service Instances Not Using Private Endpoints

> 数据来源：[BiuPoC](https://poc.biu.life/ti/caZDiO-mPhFP9vg95-4bFd6Phr7Nv8NtntmMOw6Krt7G1w_oP_XAdt4gkKbzXnJsBVyIRGHIdw2IQgBh8nhy3VEHQJoDRnsDxhuB85Ku3DqkNh2v29MLxIqU06Zovh60Bsnn6KLTZYrVTqVWLGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure OpenAI Private Endpoints Unconfigured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To reduce the risk of exposure to external threats and strengthens overall security for your Azure OpenAI interactions, ensure that your Azure OpenAI service instances are accessed exclusively through private endpoint connections.

## PoC

```yaml
id: azure-openai-private-endpoints-unconfigured
info:
  name: Azure OpenAI Service Instances Not Using Private Endpoints
  author: princechaddha
  severity: high
  description: |
    To reduce the risk of exposure to external threats and strengthens overall security for your Azure OpenAI interactions, ensure that your Azure OpenAI service instances are accessed exclusively through private endpoint connections.
  impact: |
    Not using private endpoints for OpenAI service instances can expose them to external threats, compromising the security of your Azure environment.
  remediation: |
    Configure all Azure OpenAI service instances to use private endpoints to enhance security and ensure that these instances are not accessible over the public internet.
  reference:
    - https://docs.microsoft.com/en-us/azure/private-link/private-endpoint-overview
  tags: cloud,devops,azure,microsoft,openai,azure-cloud-config

flow: |
  code(1);
  for (let ServiceInstance of iterate(template.serviceList)) {
    ServiceInstance = JSON.parse(ServiceInstance);
    set("name", ServiceInstance.Name);
    set("resourceGroup", ServiceInstance.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az cognitiveservices account list --output json --query '[?(kind==`OpenAI`)].{Name:name, ResourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: serviceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az cognitiveservices account show --name "$name" --resource-group "$resourceGroup" --query 'properties.privateEndpointConnections'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have private endpoint connections configured"'
# digest: 4b0a00483046022100fbffb2e6b093f781b961d876c19d527e0576808972d3b89b382cdb0272353f36022100947e6a2cf9934afc9b45991b207123cbedf3dd00437555c2aa7be081f3397a36:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-openai-private-endpoints-unconfigured-azure-openai-service-instances-not-using-priva.yaml`](../../pocs/2025/2025_azure-openai-private-endpoints-unconfigured-azure-openai-service-instances-not-using-priva.yaml)


## 参考链接

- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/use-private-endpoints.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-private-endpoints-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/network
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-openai-service-with-private-endpoints-for-network-isolation/view
- https://medium.com/@luiz.braz/using-azure-openai-in-a-secure-way-17b9e51cdcaa
