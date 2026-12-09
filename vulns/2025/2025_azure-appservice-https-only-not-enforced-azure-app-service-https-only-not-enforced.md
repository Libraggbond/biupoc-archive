---
title: 'azure-appservice-https-only-not-enforced: Azure App Service HTTPS-Only Not Enforced'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-https-only-not-enforced.yaml
biupoc_url: https://poc.biu.life/ti/mZoQ51f93MypLVaxI2hqrBmsl_xkNia8788QGKRgNStvlgKzPXJtOniMkzZaxpDTT0es1jquROVgf_LY1QTzH7PGqyOcIdvpAIxrrdPZREvWd7Eunh2PV_UDyw7mt84
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/azure/azure-appservice-https-only-not-enforced.yaml
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/https-only-enabled.md
- https://techcommunity.microsoft.com/blog/azurepaasblog/enable-https-setting-on-azure-app-service-using-azure-policy/3286603
- https://www.azadvertizer.net/azpolicyadvertizer/a4af4a39-4135-47fb-b175-47fbdf85311d.html
- https://learn.microsoft.com/en-us/answers/questions/2182807/why-is-my-default-url-for-app-service-http-***-new
- https://www.binadox.com/blog/binadox-article-enable-https-only-traffic/
- https://support.icompaas.com/support/solutions/articles/62000234757-ensure-https-only-is-enabled-for-azure-app-services
- https://aquasecurity.github.io/tfsec/v1.0.0/checks/azure/appservice/enforce-https/
- https://cmatskas.com/enforcing-https-only-traffic-and-hsts-settings-for-azure-web-apps-and-azure-functions-2/
- https://docs.microsoft.com/en-us/azure/app-service/configure-ssl-bindings#enforce-https
- https://charbelnemnom.com/enable-https-on-azure-app-services-with-azure-policy/
- https://www.azadvertizer.net/azpolicyadvertizer/Append-AppService-httpsonly.html
- https://cloud-kb.sentinelone.com/https-only-disabled
---

# azure-appservice-https-only-not-enforced: Azure App Service HTTPS-Only Not Enforced

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mZoQ51f93MypLVaxI2hqrBmsl_xkNia8788QGKRgNStvlgKzPXJtOniMkzZaxpDTT0es1jquROVgf_LY1QTzH7PGqyOcIdvpAIxrrdPZREvWd7Eunh2PV_UDyw7mt84) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure App Service web applications redirect all non-secure HTTP traffic to HTTPS in order to encrypt the communication between applications and web clients. HTTPS uses the Secure Sockets Layer (SSL)/Transport Layer Security (TLS) protocol to provide a secure connection, which is both encrypted and authenticated. This adds an extra layer of security to the HTTP requests made to the web application.

## PoC

```yaml
id: azure-appservice-https-only-not-enforced
info:
  name: Azure App Service HTTPS-Only Not Enforced
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure App Service web applications redirect all non-secure HTTP traffic to HTTPS in order to encrypt the communication between applications and web clients. HTTPS uses the Secure Sockets Layer (SSL)/Transport Layer Security (TLS) protocol to provide a secure connection, which is both encrypted and authenticated. This adds an extra layer of security to the HTTP requests made to the web application.
  impact: |
    Not enforcing HTTPS only for web applications can lead to unencrypted and unauthenticated traffic, which can be intercepted by attackers.
  remediation: |
    Enable the HTTPS-only feature on all Azure App Services to enforce all traffic to be encrypted and secure.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-ssl-bindings#enforce-https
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
      az webapp show --ids $id --query 'httpsOnly' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not enforce HTTPS-only traffic"'
# digest: 4a0a0047304502205b21176ba572cb91591fb075421949ef2c81b4bba37e8a3e3daa49566c478191022100b393a4a46fcb2b7a7f30d54a587d1e7c9676c6d969605790a87890b51807c8e7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-https-only-not-enforced-azure-app-service-https-only-not-enforced.yaml`](../../pocs/2025/2025_azure-appservice-https-only-not-enforced-azure-app-service-https-only-not-enforced.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-https-only-not-enforced.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/azure/azure-appservice-https-only-not-enforced.yaml
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/https-only-enabled.md
- https://techcommunity.microsoft.com/blog/azurepaasblog/enable-https-setting-on-azure-app-service-using-azure-policy/3286603
- https://www.azadvertizer.net/azpolicyadvertizer/a4af4a39-4135-47fb-b175-47fbdf85311d.html
- https://learn.microsoft.com/en-us/answers/questions/2182807/why-is-my-default-url-for-app-service-http-***-new
- https://www.binadox.com/blog/binadox-article-enable-https-only-traffic/
- https://support.icompaas.com/support/solutions/articles/62000234757-ensure-https-only-is-enabled-for-azure-app-services
- https://aquasecurity.github.io/tfsec/v1.0.0/checks/azure/appservice/enforce-https/
- https://cmatskas.com/enforcing-https-only-traffic-and-hsts-settings-for-azure-web-apps-and-azure-functions-2/
- https://docs.microsoft.com/en-us/azure/app-service/configure-ssl-bindings#enforce-https
- https://charbelnemnom.com/enable-https-on-azure-app-services-with-azure-policy/
- https://www.azadvertizer.net/azpolicyadvertizer/Append-AppService-httpsonly.html
- https://cloud-kb.sentinelone.com/https-only-disabled
