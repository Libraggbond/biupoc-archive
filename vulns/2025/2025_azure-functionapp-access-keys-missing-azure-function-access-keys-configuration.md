---
title: 'azure-functionapp-access-keys-missing: Azure Function Access Keys Configuration'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Function App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-access-keys-missing.yaml
biupoc_url: https://poc.biu.life/ti/Ugza8Rnb7QpMWLhZYMyTHrK2c1FUNOf-rVBQArqISb_ia68OudCKzlkc6gulSKLeGLJiIzPFgWd6XjQyhakt4wdK77skDhUR-zH-PMXFF8VoF-QWYr_IqiJY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-access-keys-missing.yaml
- https://techcommunity.microsoft.com/blog/appsonazureblog/troubleshooting-azure-functions-key-creation-failures/2394035
- https://learn.microsoft.com/en-us/answers/questions/196946/azure-function-host-keys-missing
- https://robbowman.github.io/azure/function-app-host-keys-missing/
- https://learn.microsoft.com/en-us/azure/azure-functions/function-keys-how-to
- https://dev.to/massimobonanni/azure-functions-tips-where-are-our-function-app-keys-ii0
- https://mikestephenson.me/2025/11/13/troubleshooting-function-app-host-keys-wont-load/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-anonymous-access.html
---

# azure-functionapp-access-keys-missing: Azure Function Access Keys Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ugza8Rnb7QpMWLhZYMyTHrK2c1FUNOf-rVBQArqISb_ia68OudCKzlkc6gulSKLeGLJiIzPFgWd6XjQyhakt4wdK77skDhUR-zH-PMXFF8VoF-QWYr_IqiJY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Function App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To follow Azure cloud security best practices and prevent anonymous access, ensure that all the HTTP-triggered Azure functions managed with Microsoft Azure Function App are configured to use access keys to securely invoke functions via URLs. Access keys with a HOST scope (i.e., function keys) can be used to access all HTTP-triggered functions within the Azure Function App.

## PoC

```yaml
id: azure-functionapp-access-keys-missing
info:
  name: Azure Function Access Keys Configuration
  author: princechaddha
  severity: high
  description: |
    To follow Azure cloud security best practices and prevent anonymous access, ensure that all the HTTP-triggered Azure functions managed with Microsoft Azure Function App are configured to use access keys to securely invoke functions via URLs. Access keys with a HOST scope (i.e., function keys) can be used to access all HTTP-triggered functions within the Azure Function App.
  impact: |
    If HTTP-triggered functions do not utilize access keys, they may be vulnerable to unauthorized access and security breaches.
  remediation: |
    Configure access keys for HTTP-triggered functions in Azure Function App to enforce secure and authorized function invocations.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-functions/functions-bindings-http-webhook-trigger?tabs=csharp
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
      az functionapp list --query '[*].{name:name, resourceGroup:resourceGroup}' --output json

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
      az functionapp keys list --name $name --resource-group $resourceGroup --query 'functionKeys' --output json

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - 'name + " has no function keys configured for HTTP-triggered functions"'
# digest: 4a0a0047304502201ebe081184f364481e8c2700dd2195192b73e279e9f19512a3ce194e8f69e9a7022100f5214ea3ca1c28c79b0c88edd3d247adeb24a4ce250e5d3ae1dd3cd9fba74439:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-access-keys-missing-azure-function-access-keys-configuration.yaml`](../../pocs/2025/2025_azure-functionapp-access-keys-missing-azure-function-access-keys-configuration.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-access-keys-missing.yaml
- https://techcommunity.microsoft.com/blog/appsonazureblog/troubleshooting-azure-functions-key-creation-failures/2394035
- https://learn.microsoft.com/en-us/answers/questions/196946/azure-function-host-keys-missing
- https://robbowman.github.io/azure/function-app-host-keys-missing/
- https://learn.microsoft.com/en-us/azure/azure-functions/function-keys-how-to
- https://dev.to/massimobonanni/azure-functions-tips-where-are-our-function-app-keys-ii0
- https://mikestephenson.me/2025/11/13/troubleshooting-function-app-host-keys-wont-load/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Functions/azure-function-anonymous-access.html
