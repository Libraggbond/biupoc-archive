---
title: 'azure-budget-alerts-missing: Azure Budget Alerts Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-budget-alerts-missing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-budget-alerts-missing.yaml
biupoc_url: https://poc.biu.life/ti/yRaakKP6Yw0OipNu-RUI5o0UliN0F9ocKfmM_aZQz66SRhVJk5xo3G9na9sI_IdqKLatffDi7ZVwTf1mZQVLAnjkLmhKOV1RlBe0m_0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-budget-alerts-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-cost-alerts-and-budgets-to-prevent-bill-shock/view
- https://tieva.co.uk/blog/how-to-set-up-azure-budgets-and-alerts-the-smart-way
- https://www.cloudcostchefs.com/docs/tools/azure-batch-budget-bake
---

# azure-budget-alerts-missing: Azure Budget Alerts Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yRaakKP6Yw0OipNu-RUI5o0UliN0F9ocKfmM_aZQz66SRhVJk5xo3G9na9sI_IdqKLatffDi7ZVwTf1mZQVLAnjkLmhKOV1RlBe0m_0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-budget-alerts-missing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Keeping the cost of your Microsoft Azure cloud infrastructure under control is vital for your organization. It's important to ensure that budget exceeding alerts are created to prevent unexpected expenditure within your Azure account.

## PoC

```yaml
id: azure-budget-alerts-missing
info:
  name: Azure Budget Alerts Not Configured
  author: princechaddha
  severity: high
  description: |
    Keeping the cost of your Microsoft Azure cloud infrastructure under control is vital for your organization. It's important to ensure that budget exceeding alerts are created to prevent unexpected expenditure within your Azure account.
  impact: |
    Lack of budget alerts can lead to unexpected costs, potentially exceeding budget limits without timely notifications.
  remediation: |
    Create and configure budget alerts in your Azure account to monitor and manage cloud expenditures effectively.
  reference:
    - https://docs.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
  tags: cloud,devops,azure,microsoft,budget,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az consumption budget list --output json

    matchers:
      - type: regex
        regex:
          - '(?m)^\[\]$'

    extractors:
      - type: dsl
        dsl:
          - '"There are no budget alerts set up for cost monitoring in the Microsoft Azure cloud subscription"'
# digest: 490a004630440220743a5140c3a19a8b1faf016db2a4321c8f29ac24e8613bea9fe1eff5eaae162d02205eaa62a1d8d97e068416c79af5adddc97d1a761fe71f53b6d6a51d39fdf04009:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-budget-alerts-missing-azure-budget-alerts-not-configured.yaml`](../../pocs/2025/2025_azure-budget-alerts-missing-azure-budget-alerts-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/subscriptions/azure-budget-alerts-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-cost-alerts-and-budgets-to-prevent-bill-shock/view
- https://tieva.co.uk/blog/how-to-set-up-azure-budgets-and-alerts-the-smart-way
- https://www.cloudcostchefs.com/docs/tools/azure-batch-budget-bake
