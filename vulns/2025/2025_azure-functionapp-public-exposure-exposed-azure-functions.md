---
title: 'azure-functionapp-public-exposure: Exposed Azure Functions'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Function App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-public-exposure.yaml
biupoc_url: https://poc.biu.life/ti/wLqbWBSD6JgPG287gJQEMYeKcRMkdpldPBxj4JrfGRiEnYTfnlaOjnOlUCIaj1J-mUVbSWvcPFPZXnGerSkg1clIXjBKWxk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-public-exposure.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-exposed.html
- https://www.cyngular.com/resource-center/azure-function-apps-the-hidden-dangers-of-overexposed-http-triggers/
- https://learn.microsoft.com/en-us/azure/azure-functions/security-concepts
- https://www.azadvertizer.net/azpolicyadvertizer/969ac98b-88a8-449f-883c-2e9adb123127.html
- https://hub.prowler.com/check/app_function_not_publicly_accessible
- https://www.binadox.com/blog/binadox-article-azure-function-exposed/
- https://github.com/praetorian-inc/nebula/issues/249
- https://www.cyberbit.com/campaign/cve-2026-21532-information-disclosure-vulnerability/
- https://pentest-tools.com/vulnerabilities-exploits/azure-functions-hostjson-configuration-exposure_28683
---

# azure-functionapp-public-exposure: Exposed Azure Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wLqbWBSD6JgPG287gJQEMYeKcRMkdpldPBxj4JrfGRiEnYTfnlaOjnOlUCIaj1J-mUVbSWvcPFPZXnGerSkg1clIXjBKWxk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Function App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To follow Azure cloud security best practices and prevent public exposure, ensure that the functions managed with Microsoft Azure Function App are not publicly accessible. An Azure function is considered publicly accessible when it is configured to allow inbound access through the default (public) endpoint.

## PoC

```yaml
id: azure-functionapp-public-exposure
info:
  name: Exposed Azure Functions
  author: princechaddha
  severity: high
  description: |
    To follow Azure cloud security best practices and prevent public exposure, ensure that the functions managed with Microsoft Azure Function App are not publicly accessible. An Azure function is considered publicly accessible when it is configured to allow inbound access through the default (public) endpoint.
  impact: |
    Allowing public network access to Azure Functions can expose sensitive business logic and data to potential security risks.
  remediation: |
    Configure Azure Functions to restrict access from the public network by setting the 'publicNetworkAccess' to 'Disabled'.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-functions/functions-networking-options
  tags: cloud,devops,azure,microsoft,functionapp,azure-cloud-config

flow: |
  code(1);
  for (let AppData of iterate(template.functionApps)) {
    AppData = JSON.parse(AppData);
    set("name", AppData.name);
    set("resourceGroup", AppData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az functionapp list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: functionApps
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az functionapp show --name $name --resource-group $resourceGroup --query 'publicNetworkAccess' --output json

    matchers:
      - type: word
        words:
          - "Enabled"

    extractors:
      - type: dsl
        dsl:
          - 'name + " is publicly accessible and should restrict network access"'
# digest: 4a0a00473045022031031080aeb92e85be7233928cac72599d4bd438e6f71ff75cba383650268d230221009cffe8aaf410c462e3c954a9011753f23d7cb5bce18d4610db5064ae5a404556:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-public-exposure-exposed-azure-functions.yaml`](../../pocs/2025/2025_azure-functionapp-public-exposure-exposed-azure-functions.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-public-exposure.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-exposed.html
- https://www.cyngular.com/resource-center/azure-function-apps-the-hidden-dangers-of-overexposed-http-triggers/
- https://learn.microsoft.com/en-us/azure/azure-functions/security-concepts
- https://www.azadvertizer.net/azpolicyadvertizer/969ac98b-88a8-449f-883c-2e9adb123127.html
- https://hub.prowler.com/check/app_function_not_publicly_accessible
- https://www.binadox.com/blog/binadox-article-azure-function-exposed/
- https://github.com/praetorian-inc/nebula/issues/249
- https://www.cyberbit.com/campaign/cve-2026-21532-information-disclosure-vulnerability/
- https://pentest-tools.com/vulnerabilities-exploits/azure-functions-hostjson-configuration-exposure_28683
