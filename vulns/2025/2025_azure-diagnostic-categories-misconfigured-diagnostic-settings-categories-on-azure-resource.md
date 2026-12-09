---
title: 'azure-diagnostic-categories-misconfigured: Diagnostic Settings Categories on Azure Resources not configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Diagnostic Categories
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diagnostic-categories-misconfigured.yaml
biupoc_url: https://poc.biu.life/ti/1sztrNQoDi0FrP62F9arYSqQBBRWBUYMEfKq93NTur7AsXy-Brqtvu1OnQ4g8C_g9CX4pnLfF2ZEsHlluc7HSkK7hRUckLMlt9Fcwrt43jNt4HzWXyZgd_j6zCOjFuGNkCVY32sO
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diagnostic-categories-misconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/activity-logs/config-export/configure-diagnostic-settings-legacy-log-profiles
- https://arinco.com.au/blog/simplifying-diagnostic-settings-in-azure-using-category-groups/
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-azure-diagnostic-settings-for-all-resources-using-terraform-for-each/view
---

# azure-diagnostic-categories-misconfigured: Diagnostic Settings Categories on Azure Resources not configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1sztrNQoDi0FrP62F9arYSqQBBRWBUYMEfKq93NTur7AsXy-Brqtvu1OnQ4g8C_g9CX4pnLfF2ZEsHlluc7HSkK7hRUckLMlt9Fcwrt43jNt4HzWXyZgd_j6zCOjFuGNkCVY32sO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Diagnostic Categories
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that diagnostic settings are configured to log the appropriate activities from the Azure Monitor control/management plane. Proper configuration of diagnostic settings is crucial for effective monitoring and capturing essential management activities performed by resources on the Azure platform.

## PoC

```yaml
id: azure-diagnostic-categories-misconfigured
info:
  name: Diagnostic Settings Categories on Azure Resources not configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that diagnostic settings are configured to log the appropriate activities from the Azure Monitor control/management plane. Proper configuration of diagnostic settings is crucial for effective monitoring and capturing essential management activities performed by resources on the Azure platform.
  impact: |
    Misconfigured diagnostic settings can lead to inadequate logging of control and management activities, increasing the risk of unnoticed malicious activities or misconfigurations.
  remediation: |
    Configure diagnostic settings for each Azure resource to log necessary activities from the control/management plane, ensuring that all important events are captured and reviewed regularly for anomalies.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/essentials/diagnostic-settings
  tags: cloud,devops,azure,microsoft,diagnostic,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings subscription list --query 'value[*].{"name": name, "logs": logs}' --output json

    matchers:
      - type: word
        words:
          - '"enabled": false'

    extractors:
      - type: dsl
        dsl:
          - '"The configuration of the verified diagnostic setting for “Administrative”, “Security”, “Alert”, and “Policy” is not compliant."'
# digest: 4a0a0047304502210099c5a3283f6008b08b1f3e830f1d42e281224b93a07e0a9a2a9694b90e5f9f8202204e2b7c6a4dc46e526255772693148610bb3a4876a28d9f65e71e3af5a98ec2f7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-diagnostic-categories-misconfigured-diagnostic-settings-categories-on-azure-resource.yaml`](../../pocs/2025/2025_azure-diagnostic-categories-misconfigured-diagnostic-settings-categories-on-azure-resource.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diagnostic-categories-misconfigured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/activity-logs/config-export/configure-diagnostic-settings-legacy-log-profiles
- https://arinco.com.au/blog/simplifying-diagnostic-settings-in-azure-using-category-groups/
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-azure-diagnostic-settings-for-all-resources-using-terraform-for-each/view
