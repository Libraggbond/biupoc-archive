---
title: 'azure-appservice-http2-not-enabled: Azure App Service HTTP/2 Not Enabled'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-http2-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/w89y5aoy8mPE_tcObuHcRcQO5_dIOk468NBiRRhDiCCCj7-2xtjvtct6pYIl78lNxtwi7ztxPCExoD3P1tkhstd1CU19DhemiAj19xeTX6v2iw79Alc
references:
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/http-2.0-enabled.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-http-2-for-app-service-web-applications.html
- https://tomssl.com/how-to-enable-http-2-in-azure-app-service/
- https://ppolyzos.com/2018/05/18/enable-http-2-in-azure-app-service/
- https://stackoverflow.com/questions/51332237/app-service-http-2-not-working
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/azure/appservice/enable-http2/
- https://support.icompaas.com/support/solutions/articles/62000234766-ensure-http-2-is-enabled-http20enabled-set-to-true-for-azure-web-apps-and-app-services-if-in
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-8
- https://www.azadvertizer.net/azpolicyadvertizer/8c122334-9d20-4eb8-89ea-ac9a705b74ae.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-appservice-http2-not-enabled: Azure App Service HTTP/2 Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w89y5aoy8mPE_tcObuHcRcQO5_dIOk468NBiRRhDiCCCj7-2xtjvtct6pYIl78lNxtwi7ztxPCExoD3P1tkhstd1CU19DhemiAj19xeTX6v2iw79Alc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure App Service web applications are using the latest version of the HTTP protocol (i.e. HTTP/2) in order to make your web applications load faster. HTTP 2.0 represents a major upgrade of the HTTP/1.1 protocol, with the primary goals of reducing the impact of latency and connection load on web servers through full request and response multiplexing, minimizing protocol overhead via HTTP header field compression, and supporting HTTP request prioritization and server push.

## PoC

```yaml
id: azure-appservice-http2-not-enabled
info:
  name: Azure App Service HTTP/2 Not Enabled
  author: princechaddha
  severity: low
  description: |
    Ensure that your Microsoft Azure App Service web applications are using the latest version of the HTTP protocol (i.e. HTTP/2) in order to make your web applications load faster. HTTP 2.0 represents a major upgrade of the HTTP/1.1 protocol, with the primary goals of reducing the impact of latency and connection load on web servers through full request and response multiplexing, minimizing protocol overhead via HTTP header field compression, and supporting HTTP request prioritization and server push.
  impact: |
    Not using HTTP/2 can result in slower web applications due to increased latency and connection load.
  remediation: |
    Enable HTTP/2 on your Azure App Service web applications to improve their performance and adhere to modern web standards.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-language-http2
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let WebAppId of iterate(template.webAppIds)) {
    set("id", WebAppId);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az webapp list --query '[*].id' --output json

    extractors:
      - type: json
        name: webAppIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp config show --ids $id --query 'http20Enabled' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have HTTP/2 enabled"'
# digest: 4a0a00473045022100f7d0215f7672b4f0a16a3ad3d3dc1889a424e14d098ac25f20c83a7959080b9f02207240116d62fd78868d1eea9d0e9e0bad7d8bf438e0b58d30da830ae22d5d2a06:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-http2-not-enabled-azure-app-service-http-2-not-enabled.yaml`](../../pocs/2025/2025_azure-appservice-http2-not-enabled-azure-app-service-http-2-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-http2-not-enabled.yaml
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/http-2.0-enabled.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-http-2-for-app-service-web-applications.html
- https://tomssl.com/how-to-enable-http-2-in-azure-app-service/
- https://ppolyzos.com/2018/05/18/enable-http-2-in-azure-app-service/
- https://stackoverflow.com/questions/51332237/app-service-http-2-not-working
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/azure/appservice/enable-http2/
- https://support.icompaas.com/support/solutions/articles/62000234766-ensure-http-2-is-enabled-http20enabled-set-to-true-for-azure-web-apps-and-app-services-if-in
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-8
- https://www.azadvertizer.net/azpolicyadvertizer/8c122334-9d20-4eb8-89ea-ac9a705b74ae.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
