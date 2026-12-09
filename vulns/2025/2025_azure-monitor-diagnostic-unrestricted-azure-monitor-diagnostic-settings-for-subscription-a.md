---
title: 'azure-monitor-diagnostic-unrestricted: Azure Monitor Diagnostic Settings for Subscription Activity Log Export Check'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Monitor Diagnostic
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-monitor-diagnostic-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/O3Wmzi6XSnBWAjEYVs6Rua-Qqq7j_YhaYdMljtweLFqLl3ZKMAHwmf9VwEXNAicMATiI6fAKUVDVIIL_ctcRx9aNNGE12O_6DYLAflv1N4BfvtQ_Uv5MF_xd8XkA5ZBD-Io5f8ujXJt3gPbZfUDL1604Arl0iQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/azure-monitor-diagnostic-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/activity-logs/config-export/configuring-azure-activity-log-export-comprehensive-guide
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Monitor/diagnostic-settings-subscription-activity-logs.html
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v5.0.0_L1.audit:909892590a81c202ca258a12142db918
- https://hub.prowler.com/check/monitor_diagnostic_settings_exists
- https://docs.datadoghq.com/security/default_rules/def-000-tcb/
---

# azure-monitor-diagnostic-unrestricted: Azure Monitor Diagnostic Settings for Subscription Activity Log Export Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O3Wmzi6XSnBWAjEYVs6Rua-Qqq7j_YhaYdMljtweLFqLl3ZKMAHwmf9VwEXNAicMATiI6fAKUVDVIIL_ctcRx9aNNGE12O_6DYLAflv1N4BfvtQ_Uv5MF_xd8XkA5ZBD-Io5f8ujXJt3gPbZfUDL1604Arl0iQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Monitor Diagnostic
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure Monitor Diagnostic Settings are configured to export activity logs for the selected Microsoft Azure subscription. This helps in maintaining a record of all operational actions which are crucial for security and operational auditing.

## PoC

```yaml
id: azure-monitor-diagnostic-unrestricted
info:
  name: Azure Monitor Diagnostic Settings for Subscription Activity Log Export Check
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure Monitor Diagnostic Settings are configured to export activity logs for the selected Microsoft Azure subscription. This helps in maintaining a record of all operational actions which are crucial for security and operational auditing.
  impact: |
    Not having diagnostic settings configured to export activity logs can lead to a lack of visibility into operational actions within the subscription, increasing the risk of undetected malicious activities or misconfigurations.
  remediation: |
    Configure Azure Monitor Diagnostic Settings to export activity logs. Refer to the Azure documentation on how to set up diagnostic settings for activity log export.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log
  tags: cloud,devops,azure,microsoft,monitor,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings subscription list --query 'value[*].id' --output json

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"Azure Monitor Diagnostic Settings for Subscription Activity Log Export are not configured."'
# digest: 4a0a00473045022014d2afe58bb4a187acb33961c47d8ea3a7a5b4ce4f95441247c802c6216be9df022100de89117ba583753296ad5d8b3317251c4acd742c9bd5b00d7bda8c7e756d7947:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-monitor-diagnostic-unrestricted-azure-monitor-diagnostic-settings-for-subscription-a.yaml`](../../pocs/2025/2025_azure-monitor-diagnostic-unrestricted-azure-monitor-diagnostic-settings-for-subscription-a.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-monitor-diagnostic-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/azure-monitor-diagnostic-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/activity-logs/config-export/configuring-azure-activity-log-export-comprehensive-guide
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Monitor/diagnostic-settings-subscription-activity-logs.html
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v5.0.0_L1.audit:909892590a81c202ca258a12142db918
- https://hub.prowler.com/check/monitor_diagnostic_settings_exists
- https://docs.datadoghq.com/security/default_rules/def-000-tcb/
