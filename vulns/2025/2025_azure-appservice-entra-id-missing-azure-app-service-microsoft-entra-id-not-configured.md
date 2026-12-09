---
title: 'azure-appservice-entra-id-missing: Azure App Service Microsoft Entra ID Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure app service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-entra-id-missing.yaml
biupoc_url: https://poc.biu.life/ti/ZD9PkR8433hIXlAz3-hdJrlKpXsZGulOZDiWASlc8wLF6qcyxqAOCd_wjCaSUuZiX8V6CQCBqwjH_fz4RriJw3-ynScbLXGM_-fB1B-lDEfyDa7ZarIlw2DZXhORZfAMhf2ywTE
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-provider-aad
- https://support.icompaas.com/support/solutions/articles/62000229875-ensure-app-service-authentication-is-set-up-for-apps-in-azure-app-service
- https://www.youtube.com/watch?v=lWmBJWk08jM
- https://learn.microsoft.com/en-us/answers/questions/5558213/how-should-we-setup-azure-app-service-and-microsof
---

# azure-appservice-entra-id-missing: Azure App Service Microsoft Entra ID Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZD9PkR8433hIXlAz3-hdJrlKpXsZGulOZDiWASlc8wLF6qcyxqAOCd_wjCaSUuZiX8V6CQCBqwjH_fz4RriJw3-ynScbLXGM_-fB1B-lDEfyDa7ZarIlw2DZXhORZfAMhf2ywTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure app service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that registration with Microsoft Entra ID is enabled for Microsoft Azure App Service web applications so that your applications can connect to other Azure cloud services securely without the need of access credentials such as user names and passwords.

## PoC

```yaml
id: azure-appservice-entra-id-missing
info:
  name: Azure App Service Microsoft Entra ID Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that registration with Microsoft Entra ID is enabled for Microsoft Azure App Service web applications so that your applications can connect to other Azure cloud services securely without the need of access credentials such as user names and passwords.
  impact: |
    If the Microsoft Entra ID is not configured, it could prevent secure and simplified access to cloud services, potentially leading to manual management of credentials and increased security risks.
  remediation: |
    Enable the Microsoft Entra ID for Azure App Services to ensure secure connectivity to other Azure services without manual credential handling.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/overview-managed-identity
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let AppServiceData of iterate(template.appServiceList)) {
    AppServiceData = JSON.parse(AppServiceData);
    set("id", AppServiceData.id);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az webapp list --output json --query '[*].{id:id}'

    extractors:
      - type: json
        name: appServiceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp identity show --ids "$ids" --query 'principalId' --output json

    matchers:
      - type: word
        part: all
        words:
          - ""

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have Microsoft Entra ID configured"'
# digest: 490a0046304402200112f597f39d25460baec619aa0db72093af54e793f9e34ab68b0db1fe300ffe0220100bb2e6b64c9b73403942616a24587eb0a3205702f23c0dd0bac92247372ae5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-entra-id-missing-azure-app-service-microsoft-entra-id-not-configured.yaml`](../../pocs/2025/2025_azure-appservice-entra-id-missing-azure-app-service-microsoft-entra-id-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-entra-id-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-provider-aad
- https://support.icompaas.com/support/solutions/articles/62000229875-ensure-app-service-authentication-is-set-up-for-apps-in-azure-app-service
- https://www.youtube.com/watch?v=lWmBJWk08jM
- https://learn.microsoft.com/en-us/answers/questions/5558213/how-should-we-setup-azure-app-service-and-microsof
