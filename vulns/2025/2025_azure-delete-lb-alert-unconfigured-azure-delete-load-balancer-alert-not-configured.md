---
title: 'azure-delete-lb-alert-unconfigured: Azure Delete Load Balancer Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-delete-lb-alert-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/zMaB7CiHM5biMQFld84-6rQ2HIpv8cxcRsNHhO23AD9eabXCVgiZme-BKqaE5hV6_R4e098JMzKzjWgwvaJG4NuTkSExkzt4lvoAxfuMjJa1psAnk-hf8QfxLSo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-delete-lb-alert-unconfigured.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-load-balancer-alert-in-use/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-load-balancer-alert-in-use.html
- https://learn.microsoft.com/en-us/troubleshoot/azure/load-balancer/load-balancer-common-deployment-errors
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-delete-lb-alert-unconfigured: Azure Delete Load Balancer Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zMaB7CiHM5biMQFld84-6rQ2HIpv8cxcRsNHhO23AD9eabXCVgiZme-BKqaE5hV6_R4e098JMzKzjWgwvaJG4NuTkSExkzt4lvoAxfuMjJa1psAnk-hf8QfxLSo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Load Balancer" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Load Balancer (loadBalancers)'".

## PoC

```yaml
id: azure-delete-lb-alert-unconfigured
info:
  name: Azure Delete Load Balancer Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Load Balancer" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Load Balancer (loadBalancers)'".
  impact: |
    Failing to configure alerts for "Delete Load Balancer" events can allow unauthorized or accidental deletions to go unnoticed, posing serious risks to network availability and security.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Delete Load Balancer" events by setting the alert condition to "Microsoft.Network/loadBalancers/delete" and attaching an action group for notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,load-balancer,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("id", AlertData);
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
        name: alertList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert show --ids "$id" --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Network/loadBalancers/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Load Balancer events"'
# digest: 4a0a004730450221008dc7934eb307d2c6e5f77c0a6b2311262fa77eb35ade3435979d43bc5be914f8022079c5c77369dc308fd88932e623ac66f22cbca2983ac3f47a90c40f02f44c656f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-delete-lb-alert-unconfigured-azure-delete-load-balancer-alert-not-configured.yaml`](../../pocs/2025/2025_azure-delete-lb-alert-unconfigured-azure-delete-load-balancer-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-delete-lb-alert-unconfigured.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://www.binadox.com/blog/binadox-article-delete-load-balancer-alert-in-use/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-load-balancer-alert-in-use.html
- https://learn.microsoft.com/en-us/troubleshoot/azure/load-balancer/load-balancer-common-deployment-errors
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
