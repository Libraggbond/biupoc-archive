---
title: 'azure-openai-public-access-disabled: Azure OpenAI Public Network Access Not Disabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-openai-public-access-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-public-access-disabled.yaml
biupoc_url: https://poc.biu.life/ti/033dRQwYuF7qNrKs5ZBZfa3YrFJSIt60Tji-SSsH8gtmz7bvzc2CjRsWOjIwKbp3pvkJg9vFqiSLMDCHshYcYwc3p0_Hlly6LkHPPqnJguv2y-3hAv_Zr28GwnvMpw
references:
- https://learn.microsoft.com/en-us/answers/questions/1489239/azure-open-ai-service-returning-error-public-acces
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/disable-all-network-access.html
- https://stackoverflow.com/questions/76672502/public-access-is-disabled-please-configure-private-endpoint-even-though-priv
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/on-your-data-configuration
- https://github.com/Azure/azure-sdk-for-net/issues/45326
- https://docs.tabulareditor.com/en/troubleshooting/azure-openai-connection-errors.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-openai-service-with-private-endpoints-for-network-isolation/view
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/network
- https://github.com/praetorian-inc/nebula/issues/256
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-openai-public-access-disabled: Azure OpenAI Public Network Access Not Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/033dRQwYuF7qNrKs5ZBZfa3YrFJSIt60Tji-SSsH8gtmz7bvzc2CjRsWOjIwKbp3pvkJg9vFqiSLMDCHshYcYwc3p0_Hlly6LkHPPqnJguv2y-3hAv_Zr28GwnvMpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-openai-public-access-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that public network access (i.e. all network access) to Microsoft Azure OpenAI service instances is disabled in order to enhance security by preventing unauthorized access.

## PoC

```yaml
id: azure-openai-public-access-disabled
info:
  name: Azure OpenAI Public Network Access Not Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that public network access (i.e. all network access) to Microsoft Azure OpenAI service instances is disabled in order to enhance security by preventing unauthorized access.
  impact: |
    Enabling public network access to Azure OpenAI service instances can lead to unauthorized access, compromising the security and integrity of the instances.
  remediation: |
    Configure the Azure OpenAI service instances to disable public network access to secure them against unauthorized external access.
  reference:
    - https://docs.microsoft.com/en-us/azure/cognitive-services/cognitive-services-apis-create-account-cli?tabs=windows
  tags: cloud,devops,azure,microsoft,openai,azure-cloud-config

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
      az cognitiveservices account list --output json --query '[?(kind==`OpenAI`)].{"name":name,"resourceGroup":resourceGroup}'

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
      az cognitiveservices account show --name "$name" --resource-group "$resourceGroup" --query '{networkAcls:properties.networkAcls.defaultAction,publicNetworkAccess:properties.publicNetworkAccess}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"networkAcls": "Allow"'
          - '"networkAcls": "null"'

      - type: word
        words:
          - '"publicNetworkAccess": "Enabled"'

    extractors:
      - type: dsl
        dsl:
          - '"$name in $resourceGroup has public network access enabled"'
# digest: 4a0a00473045022100a307116679a3bfcde8e8e662e343e414b7eb0307b7b48e8caab463a8fb1c4d1802200d15c837eb1ef033e38fdb9f6d48da4240a04cfb03831bfce2f082d7a64020a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-openai-public-access-disabled-azure-openai-public-network-access-not-disabled.yaml`](../../pocs/2025/2025_azure-openai-public-access-disabled-azure-openai-public-network-access-not-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-public-access-disabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/1489239/azure-open-ai-service-returning-error-public-acces
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/disable-all-network-access.html
- https://stackoverflow.com/questions/76672502/public-access-is-disabled-please-configure-private-endpoint-even-though-priv
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/on-your-data-configuration
- https://github.com/Azure/azure-sdk-for-net/issues/45326
- https://docs.tabulareditor.com/en/troubleshooting/azure-openai-connection-errors.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-openai-service-with-private-endpoints-for-network-isolation/view
- https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/network
- https://github.com/praetorian-inc/nebula/issues/256
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
