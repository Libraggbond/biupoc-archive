---
title: 'azure-diag-logs-not-enabled: Diagnostic Logs Not Enabled for Azure Resources'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diag-logs-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/FVAevrLJKX18nHnlRd33NSdwAaF_J9ww-fJtWRZWJajHMCaTqUV3BlIkE2A9CgI9grSKs7NVEG0Jsk9RvOX7huXzyaVpFZqWLcLzri9e3hmipxx6jByMFCLQgw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diag-logs-not-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/azure/app-service/troubleshoot-diagnostic-logs
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:398a4849b976dace1422746e7403f01c
- https://jasonmasten.com/2021/03/20/easily-enable-diagnostic-settings-for-all-your-azure-resources/
---

# azure-diag-logs-not-enabled: Diagnostic Logs Not Enabled for Azure Resources

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FVAevrLJKX18nHnlRd33NSdwAaF_J9ww-fJtWRZWJajHMCaTqUV3BlIkE2A9CgI9grSKs7NVEG0Jsk9RvOX7huXzyaVpFZqWLcLzri9e3hmipxx6jByMFCLQgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Diagnostic Logs are enabled for all the supported Azure resources to log interactions within your cloud resources. Logging every access request and operation to your cloud resources is a security best practice.

## PoC

```yaml
id: azure-diag-logs-not-enabled
info:
  name: Diagnostic Logs Not Enabled for Azure Resources
  author: princechaddha
  severity: medium
  description: |
    Ensure that Diagnostic Logs are enabled for all the supported Azure resources to log interactions within your cloud resources. Logging every access request and operation to your cloud resources is a security best practice.
  impact: |
    Failure to enable Diagnostic Logs can lead to a lack of insight into operations performed within resources, such as Azure Key Vault, which could potentially hinder the ability to perform security and compliance auditing.
  remediation: |
    Enable Diagnostic Logs for all Azure resources and ensure logs are sent to a storage account and Log Analytics Workspace or an equivalent system. Logs should be kept in accessible storage for at least one year, then moved to cold storage.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/logs/diagnostic-logs-overview
  tags: cloud,devops,azure,microsoft,diagnostic-logs,azure-cloud-config

flow: |
  code(1);
  for (let ResourceId of iterate(template.resourceIds)) {
    set("resource", ResourceId)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az resource list --output json --query '[*].id'

    extractors:
      - type: json
        name: resourceIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor diagnostic-settings list --resource $resource --query 'value'

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'resource + " does not have Diagnostic Logs enabled"'
# digest: 4a0a00473045022100cb806d8373c50bd7f414a8a5bedd40cc225e3ff000199e1914e1f523f66429dd02204cdad597f32b8032bfac50c437b172e749fececf64de99712155d54c88f7a045:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-diag-logs-not-enabled-diagnostic-logs-not-enabled-for-azure-resources.yaml`](../../pocs/2025/2025_azure-diag-logs-not-enabled-diagnostic-logs-not-enabled-for-azure-resources.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/monitor/azure-diag-logs-not-enabled.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
- https://learn.microsoft.com/en-us/azure/app-service/troubleshoot-diagnostic-logs
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:398a4849b976dace1422746e7403f01c
- https://jasonmasten.com/2021/03/20/easily-enable-diagnostic-settings-for-all-your-azure-resources/
