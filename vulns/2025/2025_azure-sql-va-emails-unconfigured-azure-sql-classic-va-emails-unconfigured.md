---
title: 'azure-sql-va-emails-unconfigured: Azure SQL Classic VA Emails Unconfigured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-va-emails-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/C1TZc0Eg2DSRtozrLD4BTrRozSpOc7_wsS3kjtDFUzxkP78Kq1ygopG5hGbFcVqTBKLx06NBCN98WyWFNsRQvL3KYkkhme6KpRKgKiA27lyHPfs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/azure/azure-sql-va-emails-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-enable-classic
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-overview
- https://learn.microsoft.com/en-us/answers/questions/1428491/vulnerability-scan-assessment-emails-not-received
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/enable-email-alerts-for-administrators-and-subscription-owners.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-that-va-setting-also-send-email-notifications-to-admins-and-subscription-owners-is-set-for-an-sql-server
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-sql-va-emails-unconfigured: Azure SQL Classic VA Emails Unconfigured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C1TZc0Eg2DSRtozrLD4BTrRozSpOc7_wsS3kjtDFUzxkP78Kq1ygopG5hGbFcVqTBKLx06NBCN98WyWFNsRQvL3KYkkhme6KpRKgKiA27lyHPfs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon SQL database servers are configured with the email addresses of the concerned data owners, admins or stakeholders in order to receive Vulnerability Assessment (VA) scan reports and alerts for critical events. This setting is only available for SQL servers using the classic SQL Vulnerability Assessment configuration. For new, express configuration, email notifications are enabled by default and cannot be customized.

## PoC

```yaml
id: azure-sql-va-emails-unconfigured
info:
  name: Azure SQL Classic VA Emails Unconfigured
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Amazon SQL database servers are configured with the email addresses of the concerned data owners, admins or stakeholders in order to receive Vulnerability Assessment (VA) scan reports and alerts for critical events. This setting is only available for SQL servers using the classic SQL Vulnerability Assessment configuration. For new, express configuration, email notifications are enabled by default and cannot be customized.
  impact: |
    Lack of email notifications for VA scans means critical alerts and reports are not reaching the responsible parties, potentially delaying the response to vulnerabilities.
  remediation: |
    Configure the email addresses for vulnerability assessment notifications in your SQL server settings to ensure alerts and reports are received by the appropriate stakeholders.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/security-overview
  tags: cloud,devops,azure,microsoft,sql-server,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.ServerName);
    set("resourceGroup", ServerData.ResourceGroupName);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql server list --query "[].{ServerName:name, ResourceGroupName:resourceGroup}" --output json

    extractors:
      - type: json
        name: serverList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql va config show --server "$name" --resource-group "$resourceGroup" --query "{StorageAccountName: storageAccount, NotificationEmails: emailAdmins}" --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"emails": []'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has no emails configured for VA notifications"'
# digest: 490a00463044022031c797b7b6cadb848835cf794ed8fa6309b15f78dc09618cd83da7674e119b7c022049d66bffa70746b9e8938d5ff50786531d0e4bf0a9438eda9571eaf86bc250e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-va-emails-unconfigured-azure-sql-classic-va-emails-unconfigured.yaml`](../../pocs/2025/2025_azure-sql-va-emails-unconfigured-azure-sql-classic-va-emails-unconfigured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-va-emails-unconfigured.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/azure/azure-sql-va-emails-unconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-enable-classic
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-overview
- https://learn.microsoft.com/en-us/answers/questions/1428491/vulnerability-scan-assessment-emails-not-received
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/enable-email-alerts-for-administrators-and-subscription-owners.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/ensure-that-va-setting-also-send-email-notifications-to-admins-and-subscription-owners-is-set-for-an-sql-server
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
