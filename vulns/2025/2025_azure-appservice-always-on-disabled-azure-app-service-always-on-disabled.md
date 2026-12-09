---
title: 'azure-appservice-always-on-disabled: Azure App Service Always On Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-always-on-disabled.yaml
biupoc_url: https://poc.biu.life/ti/JNrhG59PfV7651ZnlwUkvnSjTx_mbUvFZKmoL-vnycbT235ma1dCIrwaTzwnqvc0Z-n9KgR_ic_xLQT79v17nvpkaI-N8yCz9N5SZ1gsS44W
references:
- https://techcommunity.microsoft.com/blog/appsonazureblog/understanding-always-on-vs-health-check-in-azure-app-service/4399899
- https://learn.microsoft.com/en-us/answers/questions/81114/cannot-turn-off-the-alwayson-feature-on-azure-app
- https://stackoverflow.com/questions/63646848/cannot-turn-off-the-alwayson-feature-on-azure-app-service
- https://cloud-kb.sentinelone.com/web-apps-always-on-disabled
- https://learn.microsoft.com/en-us/azure/app-service/configure-common
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/azr-general-214
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-appservice-always-on-disabled: Azure App Service Always On Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JNrhG59PfV7651ZnlwUkvnSjTx_mbUvFZKmoL-vnycbT235ma1dCIrwaTzwnqvc0Z-n9KgR_ic_xLQT79v17nvpkaI-N8yCz9N5SZ1gsS44W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure App Services web applications have Always On feature enabled in order to prevent applications from being idled out due to inactivity. Always On keeps your websites/web applications loaded even when there's no traffic.

## PoC

```yaml
id: azure-appservice-always-on-disabled
info:
  name: Azure App Service Always On Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure App Services web applications have Always On feature enabled in order to prevent applications from being idled out due to inactivity. Always On keeps your websites/web applications loaded even when there's no traffic.
  impact: |
    Disabling Always On may lead to your web applications being unloaded during periods of inactivity, potentially causing delayed responses to incoming traffic and impacting user experience.
  remediation: |
    Enable the Always On feature for your Azure App Services web applications to ensure they remain active and responsive at all times.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-common
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let WebAppData of iterate(template.webAppList)) {
    set("ids", WebAppData);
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
          - '.[].[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp config show --ids "$ids" --query 'alwaysOn' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"Always On feature is disabled for WebApp with ID: " + id'
# digest: 4b0a00483046022100ae78e0d6095d0c5f7f6ed6a4f7abe036e19d5466fb2524933b3edcaf118f3ffd022100f5af07e2147df64274b7ac7f000a32d8bd432d8eda2efad6db5ab432beeabbcf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-always-on-disabled-azure-app-service-always-on-disabled.yaml`](../../pocs/2025/2025_azure-appservice-always-on-disabled-azure-app-service-always-on-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-always-on-disabled.yaml
- https://techcommunity.microsoft.com/blog/appsonazureblog/understanding-always-on-vs-health-check-in-azure-app-service/4399899
- https://learn.microsoft.com/en-us/answers/questions/81114/cannot-turn-off-the-alwayson-feature-on-azure-app
- https://stackoverflow.com/questions/63646848/cannot-turn-off-the-alwayson-feature-on-azure-app-service
- https://cloud-kb.sentinelone.com/web-apps-always-on-disabled
- https://learn.microsoft.com/en-us/azure/app-service/configure-common
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/azr-general-214
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
