---
title: 'azure-entra-id-guest-users-unmonitored: Azure Entra ID Guest Users Unmonitored'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Entra ID
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activedirectory/azure-entra-id-guest-users-unmonitored.yaml
biupoc_url: https://poc.biu.life/ti/hpZuyOgPReUGF_viw8hmiqigUbB09_ICfO4RlYvFVFid6OKUEi4WywK4vaT1-lYw-zB3DN1r5zfpNxcILoUmYJlg0iKUoJVHiAE19os1I3BKF7fNfPg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activedirectory/azure-entra-id-guest-users-unmonitored.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/entra/identity/users/clean-up-stale-guest-accounts
- https://techcommunity.microsoft.com/blog/nonprofittechies/efficiently-removing-inactive-guest-users-in-m365azure/4407232
- https://blog.admindroid.com/remove-inactive-users-using-access-reviews-in-microsoft-entra/
- https://www.coreview.com/blog/microsoft-365-guest-user-governance-and-best-sharing-practices-to-protect-your-privacy
---

# azure-entra-id-guest-users-unmonitored: Azure Entra ID Guest Users Unmonitored

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hpZuyOgPReUGF_viw8hmiqigUbB09_ICfO4RlYvFVFid6OKUEi4WywK4vaT1-lYw-zB3DN1r5zfpNxcILoUmYJlg0iKUoJVHiAE19os1I3BKF7fNfPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Entra ID
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

For a Microsoft Azure business-to-business (B2B) collaboration, each Microsoft Entra ID guest user needs to be associated with a business owner or business process. Ensure that there are no unassociated Microsoft Entra ID guest users within your Microsoft Azure account when there is no need for B2B collaboration.

## PoC

```yaml
id: azure-entra-id-guest-users-unmonitored
info:
  name: Azure Entra ID Guest Users Unmonitored
  author: princechaddha
  severity: medium
  description: |
    For a Microsoft Azure business-to-business (B2B) collaboration, each Microsoft Entra ID guest user needs to be associated with a business owner or business process. Ensure that there are no unassociated Microsoft Entra ID guest users within your Microsoft Azure account when there is no need for B2B collaboration.
  impact: |
    Presence of unmonitored Microsoft Entra ID guest users can lead to unauthorized access and potential security risks within the Azure environment.
  remediation: |
    Regularly review and monitor guest users in Microsoft Entra ID to ensure each is associated with a business owner or process. Remove any unnecessary guest user accounts.
  reference:
    - https://docs.microsoft.com/en-us/azure/active-directory/external-identities/
  tags: cloud,devops,azure,microsoft,entra-id,azure-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az ad user list --query "[?userType=='Guest']" --output json

    matchers:
      - type: word
        words:
          - '"userType": "Guest"'

    extractors:
      - type: dsl
        dsl:
          - '"Azure Account han an Entra ID guest user Microsoft Entra ID"'
# digest: 490a0046304402201deaeaf272ddbd2c7c056f375dcdd2059e8af91f678849051caa58dc9f46dd9102204007bf0d7302173e6b864e8fe89cf834e2a53d6d640d1fab3af5c154cd7bee5a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-entra-id-guest-users-unmonitored-azure-entra-id-guest-users-unmonitored.yaml`](../../pocs/2025/2025_azure-entra-id-guest-users-unmonitored-azure-entra-id-guest-users-unmonitored.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activedirectory/azure-entra-id-guest-users-unmonitored.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/entra/identity/users/clean-up-stale-guest-accounts
- https://techcommunity.microsoft.com/blog/nonprofittechies/efficiently-removing-inactive-guest-users-in-m365azure/4407232
- https://blog.admindroid.com/remove-inactive-users-using-access-reviews-in-microsoft-entra/
- https://www.coreview.com/blog/microsoft-365-guest-user-governance-and-best-sharing-practices-to-protect-your-privacy
