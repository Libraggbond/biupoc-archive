---
title: 'azure-apim-tls-config-weak: Azure API Management Weak TLS Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-tls-config-weak.yaml
biupoc_url: https://poc.biu.life/ti/bKp9KdVtPKxdhrurMEzi9d75ucxdzdchkLhgYpqoJSKI1bqsVhz5A1LTDHnK8N0erULKIbS6fISjQ6YCqowwTYTBLIDhL-RpX74tv1czfNg5ZxTE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-apim-tls-config-weak.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-manage-protocols-ciphers
- https://learn.microsoft.com/en-nz/answers/questions/5878242/inquiry-on-future-deprecation-of-weak-legacy-tls-c
- https://www.binadox.com/blog/binadox-article-tls-version-check/
- https://stackoverflow.com/questions/61676583/disable-weak-tls-cipher-suites-on-apim
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/APIManagement/tls-version-check.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/azr-general-173
---

# azure-apim-tls-config-weak: Azure API Management Weak TLS Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bKp9KdVtPKxdhrurMEzi9d75ucxdzdchkLhgYpqoJSKI1bqsVhz5A1LTDHnK8N0erULKIbS6fISjQ6YCqowwTYTBLIDhL-RpX74tv1czfNg5ZxTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure API Management API gateways are not configured to use weak and deprecated TLS protocols such as TLS 1.0 and TLS 1.1. Using outdated TLS versions can expose your APIs to exploits targeting flaws in these older protocols. Ensure API gateways use the latest supported TLS version.

## PoC

```yaml
id: azure-apim-tls-config-weak
info:
  name: Azure API Management Weak TLS Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure API Management API gateways are not configured to use weak and deprecated TLS protocols such as TLS 1.0 and TLS 1.1. Using outdated TLS versions can expose your APIs to exploits targeting flaws in these older protocols. Ensure API gateways use the latest supported TLS version.
  impact: |
    Using weak or deprecated TLS protocols can lead to security breaches, as these versions contain known vulnerabilities that are targets for exploits.
  remediation: |
    Update the Azure API Management gateway configurations to disable TLS 1.0 and TLS 1.1, ensuring only the latest TLS protocols are used. Refer to the Azure documentation on updating API gateway configurations.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-configure-protocols
  tags: cloud,devops,azure,microsoft,api-management,azure-cloud-config

flow: |
  code(1);
  for (let GatewayData of iterate(template.gatewayList)) {
    GatewayData = JSON.parse(GatewayData);
    set("name", GatewayData.name);
    set("resourceGroup", GatewayData.resourceGroup);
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
        name: gatewayList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az apim show --name "$name" --resource-group "$resourceGroup" --output json --query 'customProperties'

    matchers:
      - type: word
        words:
          - 'Ssl30": "True"'
          - 'Tls10": "True"'
          - 'Tls11": "True"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in resource group " + resourceGroup + " is configured with weak TLS protocols"'
# digest: 4b0a0048304602210085676352b00c312712fa20f2e71e9f7cdb02a4de839a5d9edd48ba0b509fbffa0221008caa0d00af7c2cad3f4b9ab8ddfd7d7367fd89a7d060b397ecfb143ff8a0aee0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-tls-config-weak-azure-api-management-weak-tls-configured.yaml`](../../pocs/2025/2025_azure-apim-tls-config-weak-azure-api-management-weak-tls-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-tls-config-weak.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-apim-tls-config-weak.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-manage-protocols-ciphers
- https://learn.microsoft.com/en-nz/answers/questions/5878242/inquiry-on-future-deprecation-of-weak-legacy-tls-c
- https://www.binadox.com/blog/binadox-article-tls-version-check/
- https://stackoverflow.com/questions/61676583/disable-weak-tls-cipher-suites-on-apim
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/APIManagement/tls-version-check.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/azr-general-173
