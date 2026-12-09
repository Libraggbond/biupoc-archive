---
title: 'azure-apim-https-enforcement-missing: Azure API Management HTTPS Enforcement Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure API Management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-https-enforcement-missing.yaml
biupoc_url: https://poc.biu.life/ti/0ErkCZldMLQwCAgYyIlCa7Ssg4-XtXOU4M4b8qpPgHiqKJhOOlmkT-pW5h7etlYQcwkpUDqdo98qk3muQ3SssVCoX3WqY2qjwhgTOiWeyHFJ7rKQoYV18xgX7hAez-raW_C1DEM
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-https-enforcement-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/cloud/azure/apimanagement
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://dipolimene.medium.com/enforcing-all-requests-to-apim-over-https-2e8f4b7e03e2
- https://learn.microsoft.com/en-us/azure/api-management/
- https://www.azadvertizer.net/azpolicyadvertizer/8ac833bd-f505-48d5-887e-c993a1d3eea0.html
---

# azure-apim-https-enforcement-missing: Azure API Management HTTPS Enforcement Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0ErkCZldMLQwCAgYyIlCa7Ssg4-XtXOU4M4b8qpPgHiqKJhOOlmkT-pW5h7etlYQcwkpUDqdo98qk3muQ3SssVCoX3WqY2qjwhgTOiWeyHFJ7rKQoYV18xgX7hAez-raW_C1DEM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure API Management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure API Management APIs are configured to enforce HTTPS for all API calls in order to provide secure, encrypted communication, protect data integrity, user privacy, and comply with industry standards.

## PoC

```yaml
id: azure-apim-https-enforcement-missing
info:
  name: Azure API Management HTTPS Enforcement Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that your Azure API Management APIs are configured to enforce HTTPS for all API calls in order to provide secure, encrypted communication, protect data integrity, user privacy, and comply with industry standards.
  impact: |
    Failure to enforce HTTPS can expose API calls to interception and manipulation, potentially leading to data breaches and compliance issues.
  remediation: |
    Configure all Azure API Management APIs to enforce HTTPS by setting the URL scheme to "https" only in the API settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/api-management/api-management-howto-secure-backend
  tags: cloud,devops,azure,microsoft,apim,azure-cloud-config

flow: |
  code(1);
  for (let Service of iterate(template.serviceList)) {
    Service = JSON.parse(Service);
    set("servicename", Service.name);
    set("resourcegroup", Service.resourceGroup);
    code(2);
    for (let Api of iterate(template.apiList)) {
      set("apiid", Api);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az apim list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: serviceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az apim api list -g $resourcegroup -n $servicename  --query '[].name'

    extractors:
      - type: json
        name: apiList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az apim api show --api-id "$apiid" --service-name $servicename --resource-group $resourcegroup --query 'protocols'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "https"

      - type: word
        words:
          - "http"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Service: " + service-name + " API: " + api-id + " does not enforce HTTPS exclusively"'

      - type: dsl
        dsl:
          - stderr
# digest: 4a0a00473045022100ecd14044f77810e641f5b4aa6a0a522e34cd8baa64795b617790ab11d14b657502203a2e97c1b014ee18c5c0456a99edb46a0769507b5c03a61857e99082d85fb547:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-apim-https-enforcement-missing-azure-api-management-https-enforcement-not-configured.yaml`](../../pocs/2025/2025_azure-apim-https-enforcement-missing-azure-api-management-https-enforcement-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/apimanagement/azure-apim-https-enforcement-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/tree/main/cloud/azure/apimanagement
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://dipolimene.medium.com/enforcing-all-requests-to-apim-over-https-2e8f4b7e03e2
- https://learn.microsoft.com/en-us/azure/api-management/
- https://www.azadvertizer.net/azpolicyadvertizer/8ac833bd-f505-48d5-887e-c993a1d3eea0.html
