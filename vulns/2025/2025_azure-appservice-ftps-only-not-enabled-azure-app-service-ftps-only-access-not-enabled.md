---
title: 'azure-appservice-ftps-only-not-enabled: Azure App Service FTPS-Only Access Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-ftps-only-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/B2tvsE7Kgi_33sNrJ3Om4IkLtRJB7hNuYYHfuSI72eVpHCYMMQ4gTZVwAMwSomiclV3--o073yG-iKzQUVW4PCb8xHekKFtAnGg27OEc7_KFldp-2i3zajmCSP3pO657BP_e
references:
- https://learn.microsoft.com/en-us/azure/app-service/deploy-ftp
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-ftps-only.html
- https://learn.microsoft.com/en-us/answers/questions/1383503/what-things-i-need-to-consider-before-applying-ftp
- https://support.icompaas.com/support/solutions/articles/62000234759-ensure-ftp-state-is-set-to-ftps-only-or-disabled-for-azure-app-services
- https://www.azadvertizer.net/azpolicyadvertizer/4d24b6d4-5e53-4a4f-a7f4-618fa573ee4b.html
- https://hub.prowler.com/check/app_ftp_deployment_disabled
- https://cloudanix.com/docs/azure/audit/azureappserviceaudit/rules/azure_audit_check_enable_ftps_only
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-app-service-ftp-deployment/
- https://charbelnemnom.com/enable-ftps-on-azure-app-services-with-azure-policy/
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-app-services
---

# azure-appservice-ftps-only-not-enabled: Azure App Service FTPS-Only Access Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B2tvsE7Kgi_33sNrJ3Om4IkLtRJB7hNuYYHfuSI72eVpHCYMMQ4gTZVwAMwSomiclV3--o073yG-iKzQUVW4PCb8xHekKFtAnGg27OEc7_KFldp-2i3zajmCSP3pO657BP_e) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure App Services web applications enforce FTPS-only access to encrypt FTP traffic. FTPS (Secure FTP) is used to enhance security for your Azure web application as it adds an extra layer of security to the FTP protocol, and help you to comply with the industry standards and regulations.

## PoC

```yaml
id: azure-appservice-ftps-only-not-enabled
info:
  name: Azure App Service FTPS-Only Access Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure App Services web applications enforce FTPS-only access to encrypt FTP traffic. FTPS (Secure FTP) is used to enhance security for your Azure web application as it adds an extra layer of security to the FTP protocol, and help you to comply with the industry standards and regulations.
  impact: |
    Enabling FTPS-only access enhances the security by encrypting data transfer, thus reducing the risk of data interception and compliance violations.
  remediation: |
    Configure the Azure App Services to enforce FTPS-only access in the Azure portal or use Azure CLI commands to modify the FTPS settings.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/configure-ftp
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let WebAppId of iterate(template.webAppIdList)) {
    set("id", WebAppId);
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
        name: webAppIdList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az webapp config show --ids $id --query 'ftpsState' --output json

    matchers:
      - type: word
        words:
          - "AllAllowed"

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not enforce FTPS-only access"'
# digest: 4b0a0048304602210082d38a5a8a4a38c756410db993efea22867b87c6dc842614b07964ca72c7d75d022100c7e93e42fc559622d1c62dfc68fba38cd4058b38f5e918674f82d622a5eba385:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-ftps-only-not-enabled-azure-app-service-ftps-only-access-not-enabled.yaml`](../../pocs/2025/2025_azure-appservice-ftps-only-not-enabled-azure-app-service-ftps-only-access-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-ftps-only-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/app-service/deploy-ftp
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-ftps-only.html
- https://learn.microsoft.com/en-us/answers/questions/1383503/what-things-i-need-to-consider-before-applying-ftp
- https://support.icompaas.com/support/solutions/articles/62000234759-ensure-ftp-state-is-set-to-ftps-only-or-disabled-for-azure-app-services
- https://www.azadvertizer.net/azpolicyadvertizer/4d24b6d4-5e53-4a4f-a7f4-618fa573ee4b.html
- https://hub.prowler.com/check/app_ftp_deployment_disabled
- https://cloudanix.com/docs/azure/audit/azureappserviceaudit/rules/azure_audit_check_enable_ftps_only
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-app-service-ftp-deployment/
- https://charbelnemnom.com/enable-ftps-on-azure-app-services-with-azure-policy/
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-app-services
