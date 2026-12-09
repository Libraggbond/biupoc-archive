---
title: 'azure-iam-role-resource-lock-unassigned: Azure IAM Role for Resource Locking Not Assigned'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure IAM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-iam-role-resource-lock-unassigned.yaml
biupoc_url: https://poc.biu.life/ti/b_eS9K4G1bPP352uwLYZIO4cuBKSpgyGesz9OwGyU-YzBk66hvoLDzUJdhxRCfVdTk2I0HpyvK_74ePyF_xdAo0JAbhiVz0Bx8JTTsPvNtTrzpcMYwa7agFmP24ahjltVzz4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-iam-role-resource-lock-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AccessControl/resource-lock-custom-role.html
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources
- https://support.icompaas.com/support/solutions/articles/62000229811-ensure-a-custom-role-is-assigned-permissions-for-administering-resource-locks
---

# azure-iam-role-resource-lock-unassigned: Azure IAM Role for Resource Locking Not Assigned

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_eS9K4G1bPP352uwLYZIO4cuBKSpgyGesz9OwGyU-YzBk66hvoLDzUJdhxRCfVdTk2I0HpyvK_74ePyF_xdAo0JAbhiVz0Bx8JTTsPvNtTrzpcMYwa7agFmP24ahjltVzz4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure IAM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure there is a custom IAM role assigned to manage resource locking within each Microsoft Azure subscription. Azure resource locking is a powerful protection mechanism that can prevent inadvertent modification or deletion of resources. This role should have specific permissions to read, write, and delete resource locks.

## PoC

```yaml
id: azure-iam-role-resource-lock-unassigned
info:
  name: Azure IAM Role for Resource Locking Not Assigned
  author: princechaddha
  severity: medium
  description: |
    Ensure there is a custom IAM role assigned to manage resource locking within each Microsoft Azure subscription. Azure resource locking is a powerful protection mechanism that can prevent inadvertent modification or deletion of resources. This role should have specific permissions to read, write, and delete resource locks.
  impact: |
    Failure to assign a custom IAM role for resource locking can lead to unauthorized changes or deletions of Azure resources, increasing the risk of service disruption and non-compliance with security best practices.
  remediation: |
    Create a custom IAM role with permissions for Microsoft.Authorization/locks/read, Microsoft.Authorization/locks/write, and Microsoft.Authorization/locks/delete and ensure it is assigned to an identity.
  reference:
    - https://docs.microsoft.com/en-us/azure/role-based-access-control/custom-roles
  tags: cloud,devops,azure,microsoft,resource-lock,azure-cloud-config

flow: |
  code(1);
  for (let roleName of iterate(template.roleNameList)) {
    set("roleName", roleName);
    code(2) && code(3)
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
        name: roleNameList
        internal: true
        json:
          - '.[].roleName'

  - engine:
      - sh
      - bash
    source: |
      az role definition list --name "$roleName" --query '[*].permissions[].actions[]' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Microsoft.Authorization/locks/read"
          - "Microsoft.Authorization/locks/write"
          - "Microsoft.Authorization/locks/delete"
        condition: and
        negative: true

  - engine:
      - sh
      - bash
    source: |
      az role assignment list --role "$roleName" --query '[*].principalName' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "[]"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Role " + roleName + " is not assigned to any identity. Role unutilized for resource lock management."'
# digest: 4a0a004730450220528292880851a01be7d5d5e53c8417aa350464ae227befe76f6f1d92cc47ed05022100a67e65a5bb69ad277015f02dbd260fc3676e3c24dcdb485ee37ffd5020474770:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-iam-role-resource-lock-unassigned-azure-iam-role-for-resource-locking-not-assigned.yaml`](../../pocs/2025/2025_azure-iam-role-resource-lock-unassigned-azure-iam-role-for-resource-locking-not-assigned.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-iam-role-resource-lock-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AccessControl/resource-lock-custom-role.html
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources
- https://support.icompaas.com/support/solutions/articles/62000229811-ensure-a-custom-role-is-assigned-permissions-for-administering-resource-locks
