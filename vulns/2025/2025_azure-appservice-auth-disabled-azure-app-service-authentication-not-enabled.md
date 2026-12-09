---
title: 'azure-appservice-auth-disabled: Azure App Service Authentication Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-auth-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UzDGRtT7r_56Vrug3Fh5NW8VHkkHFxBfHUK3Kq9sokUijDbbGel8z4EtnZ-ivRdlxOgIrU_IYF2LXlAa0yD8srQG_58OXCq6Hpk_lS39GHnyjLDdqSGmHQ
references:
- https://learn.microsoft.com/en-us/azure/app-service/scenario-secure-app-authentication-app-service
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-app-service-authentication.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azr-general-2
- https://www.azadvertizer.net/azpolicyadvertizer/95bccee9-a7f8-4bec-9ee9-62c3473701fc.html
- https://learn.microsoft.com/en-us/answers/questions/5570887/app-service-easyauth-stuck-enabled-shows-authentic
- https://learn.microsoft.com/en-us/azure/app-service/configure-basic-auth-disable
- https://www.azadvertizer.net/azpolicyadvertizer/5e97b776-f380-4722-a9a3-e7f0be029e79.html
- https://support.icompaas.com/support/solutions/articles/62000229875-ensure-app-service-authentication-is-set-up-for-apps-in-azure-app-service
- https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-provider-aad
- https://docs.azure.cn/en-us/app-service/overview-authentication-authorization
---

# azure-appservice-auth-disabled: Azure App Service Authentication Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UzDGRtT7r_56Vrug3Fh5NW8VHkkHFxBfHUK3Kq9sokUijDbbGel8z4EtnZ-ivRdlxOgIrU_IYF2LXlAa0yD8srQG_58OXCq6Hpk_lS39GHnyjLDdqSGmHQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that App Service Authentication feature is enabled for Microsoft Azure App Service to add an extra layer of security to the authentication process implemented by your web applications.

## PoC

```yaml
id: azure-appservice-auth-disabled
info:
  name: Azure App Service Authentication Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that App Service Authentication feature is enabled for Microsoft Azure App Service to add an extra layer of security to the authentication process implemented by your web applications.
  impact: |
    Disabling App Service Authentication can expose the application to unauthorized access and potential security vulnerabilities.
  remediation: |
    Enable the App Service Authentication feature for Azure App Services to ensure an additional layer of security for your web applications.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/overview-authentication-authorization
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let WebAppData of iterate(template.webAppList)) {
    WebAppData = JSON.parse(WebAppData);
    set("id", WebAppData.id);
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
        name: webAppList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp auth show --ids "$id" --query 'enabled' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have App Service Authentication enabled"'
# digest: 490a004630440220566eb15ec4b35e34f6bbb874fad0bec010b65d93d3b1106081bf336fc815f8f9022031beb97c6be59bff1c9106119ebecf71dc726501e2987fa5af9d93c71b1b5fe5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-auth-disabled-azure-app-service-authentication-not-enabled.yaml`](../../pocs/2025/2025_azure-appservice-auth-disabled-azure-app-service-authentication-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-auth-disabled.yaml
- https://learn.microsoft.com/en-us/azure/app-service/scenario-secure-app-authentication-app-service
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-app-service-authentication.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azr-general-2
- https://www.azadvertizer.net/azpolicyadvertizer/95bccee9-a7f8-4bec-9ee9-62c3473701fc.html
- https://learn.microsoft.com/en-us/answers/questions/5570887/app-service-easyauth-stuck-enabled-shows-authentic
- https://learn.microsoft.com/en-us/azure/app-service/configure-basic-auth-disable
- https://www.azadvertizer.net/azpolicyadvertizer/5e97b776-f380-4722-a9a3-e7f0be029e79.html
- https://support.icompaas.com/support/solutions/articles/62000229875-ensure-app-service-authentication-is-set-up-for-apps-in-azure-app-service
- https://learn.microsoft.com/en-us/azure/app-service/configure-authentication-provider-aad
- https://docs.azure.cn/en-us/app-service/overview-authentication-authorization
