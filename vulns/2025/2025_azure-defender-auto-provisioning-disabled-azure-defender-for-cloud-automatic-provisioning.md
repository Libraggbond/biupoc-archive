---
title: 'azure-defender-auto-provisioning-disabled: Azure Defender for Cloud Automatic Provisioning Disabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure defender auto provisioning disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/securitycenter/azure-defender-auto-provisioning-disabled.yaml
biupoc_url: https://poc.biu.life/ti/ChHaP-wUJeA4zPzZbbTNb7rP7zH-Yl2vuGbj9W-7hQk2zb8qXIpGu810aK-U6yRaxFiiDfXLvvGBCsE1_bS2zeJ4H_gtBQdIygERaTnN5WuSm0BCa2StrFGdoH60iYEGq5ITHg
references:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/disable-plans
- https://learn.microsoft.com/en-us/answers/questions/2278411/how-to-prevent-microsoft-defender-for-cloud-from-b
- https://www.reddit.com/r/DefenderATP/comments/1jwz32d/defender_for_cloud_disable_autodeployment_of_arc/
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-microsoft-defender-for-cloud-auto-provisioning-of-the-azure-monitor-agent/view
- https://www.youtube.com/watch?v=Ufk65R7UJCc
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L2.audit:244a9391007efe53bb0aa0e4f532dc24
- https://cloudadministrator.net/2022/10/20/enable-defender-for-cloud-auto-provisioning-agents-via-bicep/
- https://support.icompaas.com/support/solutions/articles/62000229847-ensure-that-auto-provisioning-of-microsoft-defender-for-containers-components-is-set-to-on-
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/release-notes
- https://www.powershellgallery.com/packages/monkey365/0.96.6/Content/rules%5Cfindings%5CAzure%5CDefender%5CCIS3.0%5Cazure-automatic-vm-agent-provisioning-policy-disabled.json
---

# azure-defender-auto-provisioning-disabled: Azure Defender for Cloud Automatic Provisioning Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ChHaP-wUJeA4zPzZbbTNb7rP7zH-Yl2vuGbj9W-7hQk2zb8qXIpGu810aK-U6yRaxFiiDfXLvvGBCsE1_bS2zeJ4H_gtBQdIygERaTnN5WuSm0BCa2StrFGdoH60iYEGq5ITHg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure defender auto provisioning disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the automatic provisioning extensions are enabled within the Microsoft Defender for Cloud settings to collect security data and events from your Azure virtual machines (VMs) and containers. By enabling Auto provisioning, you can ensure that the agents needed for processes such as vulnerability assessments, log analytics, and container monitoring are automatically installed on your infrastructure.

## PoC

```yaml
id: azure-defender-auto-provisioning-disabled
info:
  name: Azure Defender for Cloud Automatic Provisioning Disabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that the automatic provisioning extensions are enabled within the Microsoft Defender for Cloud settings to collect security data and events from your Azure virtual machines (VMs) and containers. By enabling Auto provisioning, you can ensure that the agents needed for processes such as vulnerability assessments, log analytics, and container monitoring are automatically installed on your infrastructure.
  impact: |
    Disabling or not configuring automatic provisioning may lead to lack of critical security data collection, hindering effective security monitoring and incident response.
  remediation: |
    Enable the automatic provisioning feature within Microsoft Defender for Cloud to ensure that all necessary security agents are automatically deployed across your Azure resources.
  reference:
    - https://docs.microsoft.com/en-us/azure/security-center/security-center-auto-provisioning
  tags: cloud,devops,azure,microsoft,defender-for-cloud,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az security auto-provisioning-setting list

    matchers:
      - type: word
        words:
          - '"autoProvision": "Off"'

    extractors:
      - type: dsl
        dsl:
          - '"Automatic Provisioning for Microsoft Defender are not enabled"'
# digest: 4b0a00483046022100d03ce238fcbfd5d6e26cfaa77938fd9a3c1288824f07807cfd301e4645097793022100b15d697f6a5205dbbbabd1df68392c4c9d6c18c3464e166fe63b6b9a8062ce61:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-defender-auto-provisioning-disabled-azure-defender-for-cloud-automatic-provisioning.yaml`](../../pocs/2025/2025_azure-defender-auto-provisioning-disabled-azure-defender-for-cloud-automatic-provisioning.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/securitycenter/azure-defender-auto-provisioning-disabled.yaml
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/disable-plans
- https://learn.microsoft.com/en-us/answers/questions/2278411/how-to-prevent-microsoft-defender-for-cloud-from-b
- https://www.reddit.com/r/DefenderATP/comments/1jwz32d/defender_for_cloud_disable_autodeployment_of_arc/
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-microsoft-defender-for-cloud-auto-provisioning-of-the-azure-monitor-agent/view
- https://www.youtube.com/watch?v=Ufk65R7UJCc
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_v2.0.0_L2.audit:244a9391007efe53bb0aa0e4f532dc24
- https://cloudadministrator.net/2022/10/20/enable-defender-for-cloud-auto-provisioning-agents-via-bicep/
- https://support.icompaas.com/support/solutions/articles/62000229847-ensure-that-auto-provisioning-of-microsoft-defender-for-containers-components-is-set-to-on-
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/release-notes
- https://www.powershellgallery.com/packages/monkey365/0.96.6/Content/rules%5Cfindings%5CAzure%5CDefender%5CCIS3.0%5Cazure-automatic-vm-agent-provisioning-policy-disabled.json
