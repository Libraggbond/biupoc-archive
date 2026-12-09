---
title: 'azure-custom-owner-role-unrestricted: Azure Custom Owner Role Available'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Custom
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-owner-role-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/t4SAq4lsDRavxPnTr4NpHZOrsmNWitEoKm_6RUJ47g4Rxk7hTmyYesgyJXn6_1JbPUQtYSuoWyvGZ4z57ZdQi-5k-HHAjhtQyhcaFapVKks_lRJppOrj
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-owner-role-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-remove-custom-owner-roles/
- https://learn.microsoft.com/en-us/azure/role-based-access-control/custom-roles
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-custom-owner-role-unrestricted: Azure Custom Owner Role Available

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t4SAq4lsDRavxPnTr4NpHZOrsmNWitEoKm_6RUJ47g4Rxk7hTmyYesgyJXn6_1JbPUQtYSuoWyvGZ4z57ZdQi-5k-HHAjhtQyhcaFapVKks_lRJppOrj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Custom
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that there are no custom subscription owner roles available in your Azure account in order to adhere to cloud security best practices and implement the principle of least privilege - the practice of providing every user the minimal amount of access required to perform its tasks.

## PoC

```yaml
id: azure-custom-owner-role-unrestricted
info:
  name: Azure Custom Owner Role Available
  author: princechaddha
  severity: medium
  description: |
    Ensure that there are no custom subscription owner roles available in your Azure account in order to adhere to cloud security best practices and implement the principle of least privilege - the practice of providing every user the minimal amount of access required to perform its tasks.
  impact: |
    Having custom owner roles can provide excessive permissions that exceed the requirements of the users, potentially leading to security vulnerabilities.
  remediation: |
    Remove any custom owner roles or modify their permissions to align with the principle of least privilege, ensuring users have only the necessary access rights to perform their duties.
  reference:
    - https://docs.microsoft.com/en-us/azure/role-based-access-control/custom-roles
  tags: cloud,devops,azure,microsoft,role-management,azure-cloud-config

flow: |
  code(1);
  for (let RoleData of iterate(template.roleList)) {
    set("roleName", RoleData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az role definition list --custom-role-only true --query '[].{roleName:roleName}' --output json

    extractors:
      - type: json
        name: roleList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az role definition list --name "$roleName" --output json --query '[?(assignableScopes == `/` || assignableScopes == `/subscriptions/` && actions == `*`)].roleName'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'roleName'

    extractors:
      - type: dsl
        dsl:
          - 'roleName + " is a custom owner role with excessive permissions"'
# digest: 4b0a00483046022100883f4fde301ddae0afd388468a91c59ae8e08040397301bb796c36aa83a81fb2022100c53059b69e1e2e9ff9c9a3b76a8ea69ba5ccec02fdcea8f3a2908a56f05718d6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-custom-owner-role-unrestricted-azure-custom-owner-role-available.yaml`](../../pocs/2025/2025_azure-custom-owner-role-unrestricted-azure-custom-owner-role-available.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-owner-role-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-remove-custom-owner-roles/
- https://learn.microsoft.com/en-us/azure/role-based-access-control/custom-roles
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
