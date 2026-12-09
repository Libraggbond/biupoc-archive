---
title: 'azure-appservice-remote-debugging-enabled: Azure App Service Remote Debugging Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-remote-debugging-enabled.yaml
biupoc_url: https://poc.biu.life/ti/FhdUp3rkaVA5eflMG-jJNPowLr4MMeUDjkX55mp2T0LCCreA9yAVPnNveGQN10Ivp8tW4xnMPrz57R7tdbifOHqQtJ6ETXOSpqfZCT8Q7h3xUDzhk-UkOyq4
references:
- https://learn.microsoft.com/en-us/visualstudio/debugger/remote-debugging-azure-app-service?view=visualstudio
- https://www.benday.com/blog/how-to-fix-azure-app-service-remote-debugging-in-visual-studio-2022
- https://azure.microsoft.com/en-us/blog/introduction-to-remote-debugging-on-azure-web-sites/
- https://stackoverflow.com/questions/70622650/remote-debugger-is-not-attaching-to-azure-app-service-with-vs2019
- https://docs.datadoghq.com/security/default_rules/9xq-bpn-wo5/
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://thegreenerman.medium.com/remote-debugging-an-azure-app-service-c89514ae8c5f
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-that-remote-debugging-is-not-enabled-for-app-services
- https://azure.github.io/AppService/2018/05/07/New-SSH-Experience-and-Remote-Debugging-for-Linux-Web-Apps.html
---

# azure-appservice-remote-debugging-enabled: Azure App Service Remote Debugging Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FhdUp3rkaVA5eflMG-jJNPowLr4MMeUDjkX55mp2T0LCCreA9yAVPnNveGQN10Ivp8tW4xnMPrz57R7tdbifOHqQtJ6ETXOSpqfZCT8Q7h3xUDzhk-UkOyq4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure App Services web applications have remote debugging disabled in order to enhance security and protect the applications from unauthorized access. Remote Debugging feature is available for web applications (e.g. ASP.NET, ASP.NET Core, Node.js, Python).

## PoC

```yaml
id: azure-appservice-remote-debugging-enabled
info:
  name: Azure App Service Remote Debugging Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure App Services web applications have remote debugging disabled in order to enhance security and protect the applications from unauthorized access. Remote Debugging feature is available for web applications (e.g. ASP.NET, ASP.NET Core, Node.js, Python).
  impact: |
    Enabling remote debugging can expose web applications to unauthorized access and potential security vulnerabilities.
  remediation: |
    Disable remote debugging for Azure App Services web applications through the Azure portal or using Azure CLI commands to enhance application security.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/troubleshoot-remote-debug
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
      az webapp list --query '[*].{id:id}' --output json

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
      az webapp config show --ids $ids --query 'remoteDebuggingEnabled' --output json

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - 'id + " has remote debugging enabled."'
# digest: 4a0a00473045022100a389ece2d0f6fa8a9633a85174d2e10ae34266780e07a12807c1ee78859161f402204c1d9cbdc25ef7c1084b085de5c5be508e076b76494aba7d1f32aa38a54d839f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-remote-debugging-enabled-azure-app-service-remote-debugging-enabled.yaml`](../../pocs/2025/2025_azure-appservice-remote-debugging-enabled-azure-app-service-remote-debugging-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-remote-debugging-enabled.yaml
- https://learn.microsoft.com/en-us/visualstudio/debugger/remote-debugging-azure-app-service?view=visualstudio
- https://www.benday.com/blog/how-to-fix-azure-app-service-remote-debugging-in-visual-studio-2022
- https://azure.microsoft.com/en-us/blog/introduction-to-remote-debugging-on-azure-web-sites/
- https://stackoverflow.com/questions/70622650/remote-debugger-is-not-attaching-to-azure-app-service-with-vs2019
- https://docs.datadoghq.com/security/default_rules/9xq-bpn-wo5/
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://thegreenerman.medium.com/remote-debugging-an-azure-app-service-c89514ae8c5f
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-that-remote-debugging-is-not-enabled-for-app-services
- https://azure.github.io/AppService/2018/05/07/New-SSH-Experience-and-Remote-Debugging-for-Linux-Web-Apps.html
