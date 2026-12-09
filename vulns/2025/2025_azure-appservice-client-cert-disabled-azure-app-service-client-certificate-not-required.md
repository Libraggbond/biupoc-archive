---
title: 'azure-appservice-client-cert-disabled: Azure App Service Client Certificate Not Required'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-client-cert-disabled.yaml
biupoc_url: https://poc.biu.life/ti/BYrzusv5O7BMXmGqG6Hcj7rIM1ApgSC5kSITLQjXHQmZn-SrUYrsmyjSt6Ks6bh1L5p9n6TY4PvcrventnlfIGMwXDfeFcMKLZoHEDrAoNfwqh1Kfgb6BuTTox3861X7oMZeeA
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-7
- https://learn.microsoft.com/en-us/azure/app-service/app-service-web-configure-tls-mutual-auth
- https://www.azadvertizer.net/azpolicyadvertizer/5bb220d9-2698-4ee4-8404-b9c30c9df609.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/azure_app_service_client_certificate_disabled/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-incoming-client-certificates.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/client-certificates-enabled.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/answers/questions/800678/web-apps-should-request-an-ssl-certificate-for-all
---

# azure-appservice-client-cert-disabled: Azure App Service Client Certificate Not Required

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BYrzusv5O7BMXmGqG6Hcj7rIM1ApgSC5kSITLQjXHQmZn-SrUYrsmyjSt6Ks6bh1L5p9n6TY4PvcrventnlfIGMwXDfeFcMKLZoHEDrAoNfwqh1Kfgb6BuTTox3861X7oMZeeA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure App Service web applications are configured to require an SSL certificate from all incoming requests, for security and compliance purposes. Once the certificate is implemented, only web clients that have this valid SSL certificate will be able to reach your web application. By default, incoming client certificates are disabled for Azure App Service web applications.

## PoC

```yaml
id: azure-appservice-client-cert-disabled
info:
  name: Azure App Service Client Certificate Not Required
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure App Service web applications are configured to require an SSL certificate from all incoming requests, for security and compliance purposes. Once the certificate is implemented, only web clients that have this valid SSL certificate will be able to reach your web application. By default, incoming client certificates are disabled for Azure App Service web applications.
  impact: |
    If incoming client certificates are not required, unauthorized clients might be able to access the web application, which can lead to security breaches.
  remediation: |
    Configure Azure App Services to require SSL certificates for incoming requests to enhance security and compliance with regulations.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-ssl-certificate#require-incoming-certificate
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let WebAppId of iterate(template.webAppIds)) {
    set("ids", WebAppId);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az webapp list --output json --query '[*].id'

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
      az webapp show --ids "$ids" --query 'clientCertEnabled' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"Client certificate not required for " + id'
# digest: 4a0a00473045022030eeea21562d0eb4fb1777807f3165349ffc47ca3fdab23e58f07a8657d3a1fc022100e9e92e23386432d2bb74bb1b4a43d791ce3980d10d734dcee9fb6703854f7f81:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-client-cert-disabled-azure-app-service-client-certificate-not-required.yaml`](../../pocs/2025/2025_azure-appservice-client-cert-disabled-azure-app-service-client-certificate-not-required.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-client-cert-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-7
- https://learn.microsoft.com/en-us/azure/app-service/app-service-web-configure-tls-mutual-auth
- https://www.azadvertizer.net/azpolicyadvertizer/5bb220d9-2698-4ee4-8404-b9c30c9df609.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/azure_app_service_client_certificate_disabled/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-incoming-client-certificates.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/client-certificates-enabled.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/answers/questions/800678/web-apps-should-request-an-ssl-certificate-for-all
