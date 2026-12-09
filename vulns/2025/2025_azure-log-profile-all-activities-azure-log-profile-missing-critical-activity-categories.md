---
title: 'azure-log-profile-all-activities: Azure Log Profile Missing Critical Activity Categories'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure-log-profile-all-activities
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-log-profile-all-activities.yaml
biupoc_url: https://poc.biu.life/ti/ttUG3oNQyF0B2b4-n9KItV6RWqYJuzv5mKNx_IKRCFwA9w5VGqNpPdLI2X7qjNfXBAg0wgiU47q7bt0z3ZIsW95KsG1r2vDsaCpMRXDKBPxDRpOXMgmBOw3m--pkk90nAiU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-log-profile-all-activities.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-audit-profile-captures-all-activities
- https://www.azadvertizer.net/azpolicyadvertizer/1a4e592a-6a6e-44a5-9814-e36264ca96e7.html
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log
- https://github.com/Azure/azure-policy/issues/1511
---

# azure-log-profile-all-activities: Azure Log Profile Missing Critical Activity Categories

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ttUG3oNQyF0B2b4-n9KItV6RWqYJuzv5mKNx_IKRCFwA9w5VGqNpPdLI2X7qjNfXBAg0wgiU47q7bt0z3ZIsW95KsG1r2vDsaCpMRXDKBPxDRpOXMgmBOw3m--pkk90nAiU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure-log-profile-all-activities
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Log Profile created for your Azure cloud activity log is configured to collect logs for all the control and management activity categories, i.e. "Write", "Delete", and "Action", for security and compliance purposes. A Log Profile controls how the activity log is exported and retained within your Microsoft Azure cloud account.

## PoC

```yaml
id: azure-log-profile-all-activities
info:
  name: Azure Log Profile Missing Critical Activity Categories
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Log Profile created for your Azure cloud activity log is configured to collect logs for all the control and management activity categories, i.e. "Write", "Delete", and "Action", for security and compliance purposes. A Log Profile controls how the activity log is exported and retained within your Microsoft Azure cloud account.
  impact: |
    Failing to capture all activity categories can lead to incomplete logging information, which might hinder security audits and compliance checks, reducing the visibility into operations within the cloud environment.
  remediation: |
    Configure the Azure Log Profile to include all necessary activity categories such as "Write", "Delete", and "Action" to ensure comprehensive logging and compliance with security policies.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/activity-log-collect
  tags: cloud,devops,azure,microsoft,log-profile,azure-cloud-config

flow: |
  code(1);
  for (let logProfileName of iterate(template.logProfileNames)) {
    set("profileName", logProfileName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor log-profiles list --query '[*].name' --output json

    extractors:
      - type: json
        name: logProfileNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor log-profiles show --name $profileName --query 'categories[]'

    matchers:
      - type: word
        words:
          - '"Write"'
          - '"Delete"'
          - '"Action"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'profileName + " missing critical activity categories in log-profile configuration"'
# digest: 490a00463044022076ca735daf84599c2633e3df583bb74b8db63feb0c98be8a8e23c871bd6234df02205cd7680db161ced7aa753d92d870283675c7c506332e6a2166292e7db91836b6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-log-profile-all-activities-azure-log-profile-missing-critical-activity-categories.yaml`](../../pocs/2025/2025_azure-log-profile-all-activities-azure-log-profile-missing-critical-activity-categories.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-log-profile-all-activities.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-logging-policies/ensure-audit-profile-captures-all-activities
- https://www.azadvertizer.net/azpolicyadvertizer/1a4e592a-6a6e-44a5-9814-e36264ca96e7.html
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log
- https://github.com/Azure/azure-policy/issues/1511
