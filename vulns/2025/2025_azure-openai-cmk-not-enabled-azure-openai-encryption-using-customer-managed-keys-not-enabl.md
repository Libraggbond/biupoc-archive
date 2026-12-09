---
title: 'azure-openai-cmk-not-enabled: Azure OpenAI Encryption using Customer-Managed Keys Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure OpenAI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-cmk-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/Y3GPIDZa1Sg5PF9cD8wzXAhFEZe4wx9ki_KDyRxezEHk1JzuOOVvgwnxuQEDBog1Bqg5NZZEWTLDvoeSTV-SwsEmf_94CCIg9c6OUDwR-Uvnf8XT6MDdslK12g4UaHtlnPCXLRwTtcRX-4-K
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-cmk-not-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/service-cmk-encrypted.html
- https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/azure-openai---configuring-customer-managed-keys-for-encryption/3814817
- https://medium.com/@arcsi1989/the-key-to-the-problem-journey-of-azure-openai-with-customer-managed-key-b27e38fc0b0e
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-openai-cmk-not-enabled: Azure OpenAI Encryption using Customer-Managed Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y3GPIDZa1Sg5PF9cD8wzXAhFEZe4wx9ki_KDyRxezEHk1JzuOOVvgwnxuQEDBog1Bqg5NZZEWTLDvoeSTV-SwsEmf_94CCIg9c6OUDwR-Uvnf8XT6MDdslK12g4UaHtlnPCXLRwTtcRX-4-K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure OpenAI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure OpenAI service instances are using Customer-Managed Keys (CMKs) instead of Microsoft-managed encryption keys (i.e., default keys used by Microsoft Azure for encryption at rest) in order to have a more granular control over your Azure OpenAI data encryption and decryption process.

## PoC

```yaml
id: azure-openai-cmk-not-enabled
info:
  name: Azure OpenAI Encryption using Customer-Managed Keys Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Microsoft Azure OpenAI service instances are using Customer-Managed Keys (CMKs) instead of Microsoft-managed encryption keys (i.e., default keys used by Microsoft Azure for encryption at rest) in order to have a more granular control over your Azure OpenAI data encryption and decryption process.
  impact: |
    Not using Customer-Managed Keys (CMKs) for Azure OpenAI instances can limit your control over encryption keys and potentially expose sensitive data to higher risks.
  remediation: |
    Configure your Azure OpenAI instances to use Customer-Managed Keys by setting up encryption key attributes in the Azure Key Vault and then linking them to your OpenAI service instances.
  reference:
    - https://docs.microsoft.com/en-us/azure/cognitive-services/encryption-key-management
  tags: cloud,devops,azure,microsoft,openai,azure-cloud-config

flow: |
  code(1);
  for (let ServiceData of iterate(template.serviceList)) {
    ServiceData = JSON.parse(ServiceData);
    set("name", ServiceData.Name);
    set("resourceGroup", ServiceData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az cognitiveservices account list --output json --query '[?(kind=="OpenAI")].{"Name":name,"ResourceGroup":resourceGroup}'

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
      az cognitiveservices account show --name "$name" --resource-group "$resourceGroup" --query '{"encryptionKey":properties.encryption.keyVaultProperties.keyName}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'encryptionKey'
          - 'null'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"$name in $resourceGroup does not use CMK"'
# digest: 4a0a0047304502202d371c0b11e99b4639048d8838040f11717757a572237352dcc017df1fd69e630221008306f773a98c3b399126912a7b9338954bb249d368db8d7922f762bb4ef4632b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-openai-cmk-not-enabled-azure-openai-encryption-using-customer-managed-keys-not-enabl.yaml`](../../pocs/2025/2025_azure-openai-cmk-not-enabled-azure-openai-encryption-using-customer-managed-keys-not-enabl.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aiservices/azure-openai-cmk-not-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AIServices/service-cmk-encrypted.html
- https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/azure-openai---configuring-customer-managed-keys-for-encryption/3814817
- https://medium.com/@arcsi1989/the-key-to-the-problem-journey-of-azure-openai-with-customer-managed-key-b27e38fc0b0e
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
