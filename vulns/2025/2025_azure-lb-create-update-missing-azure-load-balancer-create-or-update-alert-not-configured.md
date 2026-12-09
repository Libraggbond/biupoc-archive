---
title: 'azure-lb-create-update-missing: Azure Load Balancer Create or Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Load Balancer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-lb-create-update-missing.yaml
biupoc_url: https://poc.biu.life/ti/tYsSPmn7C9wtV_RffGeNzZ-e_x4w2S_-vQGi20wVEZ2iYs62M2Sccbr5EFooqOCxmayWGi0okgfmyASgHr_6dGXBfEh-unY-XK0IAcgUVMi_SlfzfwWyXqjRwuT4gYqzz8Zb1B4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-lb-create-update-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/load-balancer/monitor-load-balancer
- https://learn.microsoft.com/en-us/troubleshoot/azure/load-balancer/load-balancer-common-deployment-errors
---

# azure-lb-create-update-missing: Azure Load Balancer Create or Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tYsSPmn7C9wtV_RffGeNzZ-e_x4w2S_-vQGi20wVEZ2iYs62M2Sccbr5EFooqOCxmayWGi0okgfmyASgHr_6dGXBfEh-unY-XK0IAcgUVMi_SlfzfwWyXqjRwuT4gYqzz8Zb1B4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Load Balancer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create or Update Load Balancer" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create or Update Load Balancer (loadBalancers)'".

## PoC

```yaml
id: azure-lb-create-update-missing
info:
  name: Azure Load Balancer Create or Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create or Update Load Balancer" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create or Update Load Balancer (loadBalancers)'".
  impact: |
    Without proper alerts, unauthorized or unintended changes to load balancers might not be detected, potentially leading to security risks or operational issues.
  remediation: |
    Configure Azure activity log alerts to include events for "Create or Update Load Balancer" with proper conditions to ensure compliance and operational awareness.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,loadbalancer,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertIds)) {
    set("ids", AlertData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert list --output json --query '[?(enabled==`true`)].id'

    extractors:
      - type: json
        name: alertIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert show --ids $ids --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "allOf"

      - type: word
        words:
          - "Microsoft.Network/loadBalancers/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not have correct Create or Update Load Balancer alert configured"'
# digest: 4a0a004730450220202edf54205ae7f469993ba247fabb0860c5e009b4a057dc7dbc696355c2b8d6022100e1e561b98dbe6f1a23609ba8722b59fbb2023835ce506be4125836b77301f832:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-lb-create-update-missing-azure-load-balancer-create-or-update-alert-not-configured.yaml`](../../pocs/2025/2025_azure-lb-create-update-missing-azure-load-balancer-create-or-update-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-lb-create-update-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/load-balancer/monitor-load-balancer
- https://learn.microsoft.com/en-us/troubleshoot/azure/load-balancer/load-balancer-common-deployment-errors
