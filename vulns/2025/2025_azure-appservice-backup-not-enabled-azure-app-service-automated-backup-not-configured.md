---
title: 'azure-appservice-backup-not-enabled: Azure App Service Automated Backup Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure App Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-backup-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/ApfshZ9qNL-lRbGnTSivNeUuthdYeP3u3-yG-oL8a-y8xdt9UtwhxPXw62qU2s7g5_1sSSDF9ZCzo9q74mI71WCkw6jdeu4EWWNhtp5j-4Tv4AQFaVRAzYflHcEwyJeZWBLo
references:
- https://learn.microsoft.com/en-us/azure/app-service/manage-backup
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-automated-backups.html
- https://github.com/Azure/azure-cli/issues/28987
- https://stackoverflow.com/questions/78602062/azure-app-service-custom-backup-to-firewall-enabled-storage-account-not-working
- https://learn.microsoft.com/en-us/answers/questions/786076/secure-azure-app-service-backup
---

# azure-appservice-backup-not-enabled: Azure App Service Automated Backup Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ApfshZ9qNL-lRbGnTSivNeUuthdYeP3u3-yG-oL8a-y8xdt9UtwhxPXw62qU2s7g5_1sSSDF9ZCzo9q74mI71WCkw6jdeu4EWWNhtp5j-4Tv4AQFaVRAzYflHcEwyJeZWBLo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure App Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Backup and Restore feature is enabled and configured to create custom backups for your Microsoft Azure App Service applications.

## PoC

```yaml
id: azure-appservice-backup-not-enabled
info:
  name: Azure App Service Automated Backup Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that Backup and Restore feature is enabled and configured to create custom backups for your Microsoft Azure App Service applications.
  impact: |
    If Automated Backups are not enabled and configured, it may lead to potential data loss and non-compliance with regulatory requirements.
  remediation: |
    Enable and configure the Backup and Restore feature for Azure App Services applications through the Azure portal or Azure CLI to ensure compliance and data integrity.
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
      az webapp config backup show --webapp-name $name --resource-group $resourceGroup --output json

    matchers:
      - type: word
        part: stderr
        words:
          - "Backup configuration not found"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have automated backups enabled"'
# digest: 4b0a004830460221009023e345006bc362d6981677ef17287bdc886372a95eab24ea1d0252198aa0e1022100e1c13f7deb35af6eec29d45e919773bcf7ee455dac2a32a8ed1cd7ca3fe89316:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-appservice-backup-not-enabled-azure-app-service-automated-backup-not-configured.yaml`](../../pocs/2025/2025_azure-appservice-backup-not-enabled-azure-app-service-automated-backup-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/appservice/azure-appservice-backup-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/app-service/manage-backup
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AppService/enable-automated-backups.html
- https://github.com/Azure/azure-cli/issues/28987
- https://stackoverflow.com/questions/78602062/azure-app-service-custom-backup-to-firewall-enabled-storage-account-not-working
- https://learn.microsoft.com/en-us/answers/questions/786076/secure-azure-app-service-backup
