---
title: 'azure-custom-admin-role-unrestricted: Azure Subscription Administrator Custom Role Unrestricted Access'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Custom Admin Role Unrestricted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-admin-role-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/D6JTU3Q7JI0gF7lOXaybvq7pykdfgIZplCSbg5SREp_2iueq2Va9MW1NWzNzhhUubmejLnPU6zd7LhoJOn0D_wbBpbJiVTDvvTQaVJO4LJffDkIETcFXqeJ5cu1sQpN51etsV5FF8_4m
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-admin-role-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AccessControl/no-custom-subscription-admin.html
- https://www.binadox.com/blog/binadox-article-no-custom-subscription-admin/
- https://learn.microsoft.com/en-us/azure/role-based-access-control/custom-roles
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-custom-admin-role-unrestricted: Azure Subscription Administrator Custom Role Unrestricted Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D6JTU3Q7JI0gF7lOXaybvq7pykdfgIZplCSbg5SREp_2iueq2Va9MW1NWzNzhhUubmejLnPU6zd7LhoJOn0D_wbBpbJiVTDvvTQaVJO4LJffDkIETcFXqeJ5cu1sQpN51etsV5FF8_4m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Custom Admin Role Unrestricted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To provide optimal access security and adhere to the Principle of Least Privilege (POLP), ensure there are no custom administrator roles created for your Microsoft Azure cloud subscriptions. POLP involves assigning only the necessary privileges instead of granting full administrative access.

## PoC

```yaml
id: azure-custom-admin-role-unrestricted
info:
  name: Azure Subscription Administrator Custom Role Unrestricted Access
  author: princechaddha
  severity: high
  description: |
    To provide optimal access security and adhere to the Principle of Least Privilege (POLP), ensure there are no custom administrator roles created for your Microsoft Azure cloud subscriptions. POLP involves assigning only the necessary privileges instead of granting full administrative access.
  impact: |
    Having custom administrator roles that provide full administrative privileges can lead to overprivileged accounts, increasing the risk of security breaches or accidental changes.
  remediation: |
    Review and restrict the permissions of custom roles in Azure cloud subscriptions. Ensure that custom roles do not grant more privileges than necessary by conforming to the Principle of Least Privilege.
  reference:
    - https://docs.microsoft.com/en-us/azure/role-based-access-control/custom-roles
  tags: cloud,devops,azure,microsoft,role-based-access,azure-cloud-config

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
      az role definition list --custom-role-only true --output json --query '[].{roleName:roleName}'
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
      az role definition list --name "$roleName" --query '[*].{"assignableScopes":assignableScopes,"actions":permissions[].actions[]}' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"assignableScopes": "/'

      - type: word
        words:
          - '"actions": "*"'

    extractors:
      - type: dsl
        dsl:
          - 'roleName + " grants full administrative access and should not exist under POLP guidelines"'
# digest: 4a0a00473045022100822239ddb671a5e70f68529020acc913c61378fb22e9a5b638d9411213677994022005f83c01f95860223d5f12c7c1c1f605290958af6c1818b5ad356224b7f8d9ce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-custom-admin-role-unrestricted-azure-subscription-administrator-custom-role-unrestri.yaml`](../../pocs/2025/2025_azure-custom-admin-role-unrestricted-azure-subscription-administrator-custom-role-unrestri.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/accesscontrol/azure-custom-admin-role-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AccessControl/no-custom-subscription-admin.html
- https://www.binadox.com/blog/binadox-article-no-custom-subscription-admin/
- https://learn.microsoft.com/en-us/azure/role-based-access-control/custom-roles
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
