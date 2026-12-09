---
title: 'azure-appservice-backup-retention-missing: Azure App Service Backup Retention Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-backup-retention-missing.yaml
biupoc_url: https://poc.biu.life/ti/qIO6NhxjPCpNeCOFoBd8B8ro0pGnW-YFhdcxc2dtVRZMUDu8BPck_jsde2mscjhL2E7rPvTcomEewizs6onhgiNxp8M9b_8hjsBAg5rHFyhMYxbyuaH69wJAqo6Ail2L932uZg
references:
- https://learn.microsoft.com/en-us/azure/app-service/manage-backup
- https://stackoverflow.com/questions/59547653/azure-application-back-up-configuration-errorfailed-to-save-backup-configuratio
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-automated-backups.html
- https://www.microsoftpressstore.com/articles/article.aspx?p=3145766&seqNum=4
- https://learn.microsoft.com/en-us/answers/questions/368485/azure-app-service-backup-failing-with-generic-erro
- https://learn.microsoft.com/en-us/answers/questions/786076/secure-azure-app-service-backup
- https://www.reddit.com/r/AZURE/comments/1j3ganc/azure_app_services_backupsdr_clarification_needed/
---

# azure-appservice-backup-retention-missing: Azure App Service Backup Retention Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qIO6NhxjPCpNeCOFoBd8B8ro0pGnW-YFhdcxc2dtVRZMUDu8BPck_jsde2mscjhL2E7rPvTcomEewizs6onhgiNxp8M9b_8hjsBAg5rHFyhMYxbyuaH69wJAqo6Ail2L932uZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure App Services applications have a sufficient daily backup retention period configured for scheduled backups, in order to follow security and regulatory requirements. Prior to running this rule by the Cloud Conformity engine, the backup retention period must be configured in the rule settings, on the Cloud Conformity account dashboard. A retention value of 0 will keep backup files indefinitely.

## PoC

```yaml
id: azure-appservice-backup-retention-missing
info:
  name: Azure App Service Backup Retention Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure App Services applications have a sufficient daily backup retention period configured for scheduled backups, in order to follow security and regulatory requirements. Prior to running this rule by the Cloud Conformity engine, the backup retention period must be configured in the rule settings, on the Cloud Conformity account dashboard. A retention value of 0 will keep backup files indefinitely.
  impact: |
    Lack of a backup retention configuration can lead to non-compliance with security and regulatory requirements and potential data loss.
  remediation: |
    Configure the daily backup retention period for Azure App Services applications in the Cloud Conformity account dashboard to meet security and compliance requirements.
  reference:
    - https://docs.microsoft.com/en-us/azure/app-service/manage-backup
  tags: cloud,devops,azure,microsoft,appservice,azure-cloud-config

flow: |
  code(1);
  for (let AppServiceData of iterate(template.appServiceList)) {
    AppServiceData = JSON.parse(AppServiceData);
    set("name", AppServiceData.name);
    set("resourceGroup", AppServiceData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az webapp list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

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
      az webapp config backup show --webapp-name $name --resource-group $resourceGroup --query 'backupSchedule.retentionPeriodInDays' --output json

    matchers:
      - type: word
        part: stderr
        words:
          - "Backup configuration not found"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have a backup retention period configured"'
# digest: 490a00463044022057d177778b77e8212e836670e2156b5330cd2608fc66aa850a7a0a48c98422620220450ed59da03206da06e6a4669ceaf29660fa18b49b8306287cbd7a5b186a7bbf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-backup-retention-missing-azure-app-service-backup-retention-not-configure.yaml`](../../pocs/2025/2025_azure-appservice-backup-retention-missing-azure-app-service-backup-retention-not-configure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-backup-retention-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/manage-backup
- https://stackoverflow.com/questions/59547653/azure-application-back-up-configuration-errorfailed-to-save-backup-configuratio
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-automated-backups.html
- https://www.microsoftpressstore.com/articles/article.aspx?p=3145766&seqNum=4
- https://learn.microsoft.com/en-us/answers/questions/368485/azure-app-service-backup-failing-with-generic-erro
- https://learn.microsoft.com/en-us/answers/questions/786076/secure-azure-app-service-backup
- https://www.reddit.com/r/AZURE/comments/1j3ganc/azure_app_services_backupsdr_clarification_needed/
