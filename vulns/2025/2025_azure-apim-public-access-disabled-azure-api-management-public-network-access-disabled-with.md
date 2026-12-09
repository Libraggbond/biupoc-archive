---
title: 'azure-apim-public-access-disabled: Azure API Management Public Network Access Disabled with Private Endpoint'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-public-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Yyt4ff5ktS620idotBBykIHMhlzFdRXWfgZ0TFEuZYzMMSh1N3QZGf_TULa3KHGdK_MtSTkRIaMQRAzpRSoQq5dT58RbweNMFJe8ERCiBz8t_Pb2hWVd3P1xs57F-GzMe8YkXNNt_IGxWbvyBWhauTU
references:
- https://learn.microsoft.com/en-us/azure/api-management/private-endpoint
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/APIManagement/disable-public-network-access.html
- https://learn.microsoft.com/en-us/answers/questions/2130132/restricting-api-management-to-disable-public-netwo
- https://www.azadvertizer.net/azpolicyadvertizer/df73bd95-24da-4a4f-96b9-4e8b94b402bd.html
- https://www.srigunnala.com/post/azure/apimanamgement-private-endpoint/
- https://learn.microsoft.com/en-us/azure/api-management/virtual-network-concepts
- https://github.com/Azure/azure-rest-api-specs/issues/23683
- https://github.com/Azure/azure-rest-api-specs/issues/24947
- https://www.azadvertizer.net/azpolicyadvertizer/7ca8c8ac-3a6e-493d-99ba-c5fa35347ff2.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-apim-public-access-disabled: Azure API Management Public Network Access Disabled with Private Endpoint

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yyt4ff5ktS620idotBBykIHMhlzFdRXWfgZ0TFEuZYzMMSh1N3QZGf_TULa3KHGdK_MtSTkRIaMQRAzpRSoQq5dT58RbweNMFJe8ERCiBz8t_Pb2hWVd3P1xs57F-GzMe8YkXNNt_IGxWbvyBWhauTU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Azure API Management services configured with a private endpoint should not be publicly accessible to enhance security by ensuring that the API service instance is only accessible from within your private network, over Azure Private Link, limiting exposure to potential external threats and unauthorized access.

## PoC

```yaml
id: azure-apim-public-access-disabled
info:
  name: Azure API Management Public Network Access Disabled with Private Endpoint
  author: princechaddha
  severity: high
  description: |
    Azure API Management services configured with a private endpoint should not be publicly accessible to enhance security by ensuring that the API service instance is only accessible from within your private network, over Azure Private Link, limiting exposure to potential external threats and unauthorized access.
  impact: |
    If public network access is enabled for Azure API Management services with a private endpoint, it may expose sensitive APIs to external threats and unauthorized access, potentially leading to data breaches and other security vulnerabilities.
  remediation: |
    Disable public network access for Azure API Management services that are configured with a private endpoint to ensure they are only accessible via Azure Private Link within the private network.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-protect-backend-with-private-link
  tags: cloud,devops,azure,microsoft,api-management,azure-cloud-config

flow: |
  code(1);
  for (let ServiceData of iterate(template.serviceList)) {
    ServiceData = JSON.parse(ServiceData);
    set("name", ServiceData.name);
    set("resourceGroup", ServiceData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az apim list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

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
      az apim show --name "$name" --resource-group "$resourceGroup" --query 'publicNetworkAccess'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Enabled'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in resource group " + resourceGroup + " has public network access enabled, which should be disabled."'
# digest: 4b0a00483046022100bf15fa0002933bde6ac8ba0bae3ee5ce1d9dbd5e770004eebcf4ca264ba6d8a5022100e785cb093325de88f650534b1a26d4e2bb0d5e533e53f1d5fb0351056cf1e56c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-public-access-disabled-azure-api-management-public-network-access-disabled-with.yaml`](../../pocs/2025/2025_azure-apim-public-access-disabled-azure-api-management-public-network-access-disabled-with.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-public-access-disabled.yaml
- https://learn.microsoft.com/en-us/azure/api-management/private-endpoint
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/APIManagement/disable-public-network-access.html
- https://learn.microsoft.com/en-us/answers/questions/2130132/restricting-api-management-to-disable-public-netwo
- https://www.azadvertizer.net/azpolicyadvertizer/df73bd95-24da-4a4f-96b9-4e8b94b402bd.html
- https://www.srigunnala.com/post/azure/apimanamgement-private-endpoint/
- https://learn.microsoft.com/en-us/azure/api-management/virtual-network-concepts
- https://github.com/Azure/azure-rest-api-specs/issues/23683
- https://github.com/Azure/azure-rest-api-specs/issues/24947
- https://www.azadvertizer.net/azpolicyadvertizer/7ca8c8ac-3a6e-493d-99ba-c5fa35347ff2.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
