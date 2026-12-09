---
title: 'azure-apim-nv-plaintext-exposure: Azure API Management Non-Encrypted Named Values Exposure'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-nv-plaintext-exposure.yaml
biupoc_url: https://poc.biu.life/ti/bvpKjfu95qyYS3Iq-bP7Z_dK4e2Qf91DX16j7_ZAaFDQao-tVESCTHbby-Al2zp_3-Z0gGt0CwmoojWs1aSCmYRcU60SvE0cEgGfoBCSNQyUCwzLyKCb2JJLBJBXTa8d4BGHQ5tHYS0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/azure-apim-nv-plaintext-exposure.yaml
- https://www.binadox.com/blog/binadox-article-prevent-secrets-exposure/
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.APIM.EncryptValues/
- https://www.azadvertizer.net/azpolicyadvertizer/f1cc7827-022c-473e-836e-5a51cae0b249.html
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-properties
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
---

# azure-apim-nv-plaintext-exposure: Azure API Management Non-Encrypted Named Values Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bvpKjfu95qyYS3Iq-bP7Z_dK4e2Qf91DX16j7_ZAaFDQao-tVESCTHbby-Al2zp_3-Z0gGt0CwmoojWs1aSCmYRcU60SvE0cEgGfoBCSNQyUCwzLyKCb2JJLBJBXTa8d4BGHQ5tHYS0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all the named values used to define secret data within Azure API Management policies are encrypted in order to prevent the exposure of credentials and secrets.

## PoC

```yaml
id: azure-apim-nv-plaintext-exposure
info:
  name: Azure API Management Non-Encrypted Named Values Exposure
  author: princechaddha
  severity: high
  description: |
    Ensure that all the named values used to define secret data within Azure API Management policies are encrypted in order to prevent the exposure of credentials and secrets.
  impact: |
    Using plaintext for sensitive information in named values can expose credentials and secrets to unauthorized access, increasing the risk of data breaches.
  remediation: |
    Convert all named values storing secrets to use the secret (encrypted) type in Azure API Management to mitigate the risk of exposing sensitive information.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-properties
  tags: cloud,devops,azure,microsoft,api-management,azure-cloud-config

flow: |
  code(1);
  for (let ServiceData of iterate(template.serviceList)) {
    ServiceData = JSON.parse(ServiceData);
    set("name", ServiceData.name);
    set("resourceGroup", ServiceData.resourceGroup);
    code(2);
    for (let namedvalue of iterate(template.nvList)) {
      set("nv", namedvalue);
      code(3);
    }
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
      az apim nv list --service-name $name --resource-group $resourceGroup --query '[].name'

    extractors:
      - type: json
        name: nvList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az apim nv show --service-name $name --resource-group $resourceGroup --named-value-id $nv --query 'secret'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has named values exposed in plaintext"'
# digest: 490a0046304402206aa6631506699e9fb29cfd960d75b4e8aa09662033b723a5771e4b11a0611696022062815277722a6d88063a4f8ffa55f37c16b952fd73c8af48a40b20313972542c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-nv-plaintext-exposure-azure-api-management-non-encrypted-named-values-exposure.yaml`](../../pocs/2025/2025_azure-apim-nv-plaintext-exposure-azure-api-management-non-encrypted-named-values-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-nv-plaintext-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/azure-apim-nv-plaintext-exposure.yaml
- https://www.binadox.com/blog/binadox-article-prevent-secrets-exposure/
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.APIM.EncryptValues/
- https://www.azadvertizer.net/azpolicyadvertizer/f1cc7827-022c-473e-836e-5a51cae0b249.html
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-properties
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
