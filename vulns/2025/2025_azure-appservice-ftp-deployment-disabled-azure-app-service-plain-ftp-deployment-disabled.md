---
title: 'azure-appservice-ftp-deployment-disabled: Azure App Service Plain FTP Deployment Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure app service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-ftp-deployment-disabled.yaml
biupoc_url: https://poc.biu.life/ti/oASaKmuXi4cbF4PWcdVSTfn23_ylHmA1MPIODi_8lOymGSQ6Tr-17JKHgHr6R7AGxPEmYldGFAVJFEQ51n2rg-4AiS3wK562UdLnRoMW-w-gZtjm5Yx8Rc5gJxgCYQY
references:
- https://learn.microsoft.com/en-us/azure/app-service/deploy-ftp
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-ftp-deployments-are-disabled
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-app-service-ftp-deployment/
- https://docs.datadoghq.com/security/default_rules/def-000-cf1/
- https://support.icompaas.com/support/solutions/articles/62000219921-ensure-ftp-deployments-are-disabled
- https://learn.microsoft.com/en-us/answers/questions/702827/how-to-enforce-ftp-disablement-on-newly-created-ap
- https://stackoverflow.com/questions/50801176/how-to-disable-ftps-ftp-in-azure-functions-app-using-arm-template
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.AppService.WebSecureFtp/
- https://hub.prowler.com/check/app_ftp_deployment_disabled
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:c83653f4d0786f56010e61a105afc111
---

# azure-appservice-ftp-deployment-disabled: Azure App Service Plain FTP Deployment Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oASaKmuXi4cbF4PWcdVSTfn23_ylHmA1MPIODi_8lOymGSQ6Tr-17JKHgHr6R7AGxPEmYldGFAVJFEQ51n2rg-4AiS3wK562UdLnRoMW-w-gZtjm5Yx8Rc5gJxgCYQY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure app service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure App Services web applications are not configured to be deployed over plain FTP. Instead, the deployment can be disabled over FTP or performed over FTPS. FTPS (Secure FTP) is used to enhance security for your Azure web application as it adds an extra layer of security to the FTP protocol, and helps you to comply with industry standards and regulations.

## PoC

```yaml
id: azure-appservice-ftp-deployment-disabled
info:
  name: Azure App Service Plain FTP Deployment Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure App Services web applications are not configured to be deployed over plain FTP. Instead, the deployment can be disabled over FTP or performed over FTPS. FTPS (Secure FTP) is used to enhance security for your Azure web application as it adds an extra layer of security to the FTP protocol, and helps you to comply with industry standards and regulations.
  impact: |
    Using plain FTP for deployment could expose sensitive data to interception. Enabling FTPS or disabling FTP deployment ensures compliance with security best practices and regulations.
  remediation: |
    Configure the Azure App Services to disable FTP deployment or to use FTPS, ensuring encrypted and secure file transfers.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/deploy-ftp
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
      az webapp config show --ids $ids --output json --query 'ftpsState'

    matchers:
      - type: word
        words:
          - "AllAllowed"

    extractors:
      - type: dsl
        dsl:
          - 'ids + " has FTP deployment enabled, which is not secure"'
# digest: 490a0046304402201b0c5ab994bd0df15ea234a8ef2db2f989554b62757ab363f44040ac8361dfcc02206936ff2d8b100ab6749db8e46c398b018fb23e5f8937790e429a880ac3bca3b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-ftp-deployment-disabled-azure-app-service-plain-ftp-deployment-disabled.yaml`](../../pocs/2025/2025_azure-appservice-ftp-deployment-disabled-azure-app-service-plain-ftp-deployment-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-ftp-deployment-disabled.yaml
- https://learn.microsoft.com/en-us/azure/app-service/deploy-ftp
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-ftp-deployments-are-disabled
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/azure-app-service-ftp-deployment/
- https://docs.datadoghq.com/security/default_rules/def-000-cf1/
- https://support.icompaas.com/support/solutions/articles/62000219921-ensure-ftp-deployments-are-disabled
- https://learn.microsoft.com/en-us/answers/questions/702827/how-to-enforce-ftp-disablement-on-newly-created-ap
- https://stackoverflow.com/questions/50801176/how-to-disable-ftps-ftp-in-azure-functions-app-using-arm-template
- https://azure.github.io/PSRule.Rules.Azure/en/rules/Azure.AppService.WebSecureFtp/
- https://hub.prowler.com/check/app_ftp_deployment_disabled
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L1.audit:c83653f4d0786f56010e61a105afc111
