---
title: 'azure-appservice-tls-latest-version-missing: Azure App Service TLS Latest Version Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-tls-latest-version-missing.yaml
biupoc_url: https://poc.biu.life/ti/HzLwlCVu41-Z40U4TQ3Q8O6dRvdGiMnzvz62S_VIAy67LizTnZZ03rEMKvRaTmHzWEqMDKh3fbXF7ciRcVYiMWyUQmEIiQKYxwEMLWMGONFG0gyaP85XCn2A32uQM2RbCDSV-Rq7kWw
references:
- https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-6
- https://www.azadvertizer.net/azpolicyadvertizer/f0e6e85b-9b9f-4a4b-b67b-f730d42f1b0b.html
- https://www.azadvertizer.net/azpolicyadvertizer/ae44c1d1-0df2-4ca9-98fa-a3d3ae5b409d.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/tls-version-check.md
- https://learn.microsoft.com/en-us/azure/app-service/overview-tls
- https://azure.github.io/AppService/2018/04/17/App-Service-and-Functions-hosted-apps-can-now-update-TLS-versions!.html
---

# azure-appservice-tls-latest-version-missing: Azure App Service TLS Latest Version Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HzLwlCVu41-Z40U4TQ3Q8O6dRvdGiMnzvz62S_VIAy67LizTnZZ03rEMKvRaTmHzWEqMDKh3fbXF7ciRcVYiMWyUQmEIiQKYxwEMLWMGONFG0gyaP85XCn2A32uQM2RbCDSV-Rq7kWw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all Microsoft Azure App Service web applications are using the latest version of TLS encryption protocol to secure the applications traffic over the Internet and comply with the industry standards. This check verifies if the minimum TLS version configured is not "1.2", indicating that the latest version of TLS is not used.

## PoC

```yaml
id: azure-appservice-tls-latest-version-missing
info:
  name: Azure App Service TLS Latest Version Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that all Microsoft Azure App Service web applications are using the latest version of TLS encryption protocol to secure the applications traffic over the Internet and comply with the industry standards. This check verifies if the minimum TLS version configured is not "1.2", indicating that the latest version of TLS is not used.
  impact: |
    Using an outdated TLS version can expose the application to security vulnerabilities and non-compliance with industry standards.
  remediation: |
    Configure the minimum TLS version to "1.2" in the Azure App Service settings to ensure data is encrypted with the latest security standards.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-ssl-bindings#enforce-https
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let appData of iterate(template.appList)) {
    appData = JSON.parse(appData);
    set("id", appData.id);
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
        name: appList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp config show --ids $id --query 'minTlsVersion' --output json

    matchers:
      - type: word
        words:
          - "1.2"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the latest TLS version configured"'
# digest: 4a0a0047304502206a8f7d5ace61664435da4a71433913e520f5ad3007b68bb248d425e8f5c2d7ee022100ba22fba1b1d3c62be7fa3adb962ec8ca9752350d5005b3d9a59375ccef6e2c3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-tls-latest-version-missing-azure-app-service-tls-latest-version-not-confi.yaml`](../../pocs/2025/2025_azure-appservice-tls-latest-version-missing-azure-app-service-tls-latest-version-not-confi.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-tls-latest-version-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-6
- https://www.azadvertizer.net/azpolicyadvertizer/f0e6e85b-9b9f-4a4b-b67b-f730d42f1b0b.html
- https://www.azadvertizer.net/azpolicyadvertizer/ae44c1d1-0df2-4ca9-98fa-a3d3ae5b409d.html
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/azure/appservice/tls-version-check.md
- https://learn.microsoft.com/en-us/azure/app-service/overview-tls
- https://azure.github.io/AppService/2018/04/17/App-Service-and-Functions-hosted-apps-can-now-update-TLS-versions!.html
