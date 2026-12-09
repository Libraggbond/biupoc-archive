---
title: 'gcloud-iam-primitive-roles: Minimize the Use of Primitive Roles'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-iam-primitive-roles
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-primitive-roles.yaml
biupoc_url: https://poc.biu.life/ti/1-wk5lGmPVclj4upP8X9R1tcqlcVECax5zxr_YRPhUKfLqqphuk5-LgmhoIWI_htEuW-oMbeaveClBdIpKAG4BT_rNBuLiS6ZFG96v0x
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/minimize-primitive-role.html
- https://www.binadox.com/blog/binadox-article-minimize-primitive-role/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-10
- https://www.strongdm.com/blog/gcp-iam-roles
- https://docs.cloud.google.com/iam/docs/roles-overview
- https://agrawalkomal.medium.com/primitive-roles-in-google-cloud-c718325d37f2
- https://www.apono.io/blog/gcp-iam-roles/
- https://cloud.google.com/blog/products/identity-security/dont-get-pwned-practicing-the-principle-of-least-privilege
- https://oneuptime.com/blog/post/2026-02-17-how-to-implement-the-principle-of-least-privilege-with-predefined-iam-roles-in-gcp/view
- https://www.reddit.com/r/googlecloud/comments/10lvilj/restricting_the_use_of_primitive_roles_in_gcp/
---

# gcloud-iam-primitive-roles: Minimize the Use of Primitive Roles

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1-wk5lGmPVclj4upP8X9R1tcqlcVECax5zxr_YRPhUKfLqqphuk5-LgmhoIWI_htEuW-oMbeaveClBdIpKAG4BT_rNBuLiS6ZFG96v0x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-iam-primitive-roles
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

For production and security-critical cloud environments, limit the use of primitive roles such as "Owner", "Editor", and "Viewer" for Cloud IAM members. Instead, grant predefined roles to these IAM members to allow the least-permissive access required to perform their tasks (i.e., Principle of Least Privilege – POLP).

## PoC

```yaml
id: gcloud-iam-primitive-roles

info:
  name: Minimize the Use of Primitive Roles
  author: princechaddha
  severity: medium
  description: |
    For production and security-critical cloud environments, limit the use of primitive roles such as "Owner", "Editor", and "Viewer" for Cloud IAM members. Instead, grant predefined roles to these IAM members to allow the least-permissive access required to perform their tasks (i.e., Principle of Least Privilege – POLP).
  impact: |
    Using primitive roles can lead to overly broad access and potential security vulnerabilities, as these roles can grant extensive permissions across a wide range of resources.
  remediation: |
    Replace primitive roles with predefined or custom roles tailored to the specific needs of the users and the minimum permissions they require to perform their tasks.
  reference:
    - https://cloud.google.com/iam/docs/understanding-roles
  tags: cloud,devops,gcp,gcloud,google-cloud-iam,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let binding of iterate(template.bindings)){
      set("binding", binding)
      javascript(1)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud projects get-iam-policy $projectId --format=json

    extractors:
      - type: json
        name: bindings
        internal: true
        json:
          - '.bindings[]'

javascript:
  - code: |
      let binding = JSON.parse(template.binding);
      let role = binding.role;
      let members = binding.members.join(", ");
      let projectId = template.projectId;
      let primitiveRoles = ["roles/owner", "roles/editor", "roles/viewer"];
      if (primitiveRoles.includes(role)) {
        Export("Primitive role " + role + " used by members " + members + " in Project " + projectId);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502205cf38271366363518d970f52193b701bfdc523d4c6f168904610c6a2f989a1a8022100ba66f34ff86fbb9934c0bf144f8ea021d9ada3ba99c0cb29f5847ef4e3f3996d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-iam-primitive-roles-minimize-the-use-of-primitive-roles.yaml`](../../pocs/2025/2025_gcloud-iam-primitive-roles-minimize-the-use-of-primitive-roles.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-primitive-roles.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/minimize-primitive-role.html
- https://www.binadox.com/blog/binadox-article-minimize-primitive-role/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-iam-policies/bc-gcp-iam-10
- https://www.strongdm.com/blog/gcp-iam-roles
- https://docs.cloud.google.com/iam/docs/roles-overview
- https://agrawalkomal.medium.com/primitive-roles-in-google-cloud-c718325d37f2
- https://www.apono.io/blog/gcp-iam-roles/
- https://cloud.google.com/blog/products/identity-security/dont-get-pwned-practicing-the-principle-of-least-privilege
- https://oneuptime.com/blog/post/2026-02-17-how-to-implement-the-principle-of-least-privilege-with-predefined-iam-roles-in-gcp/view
- https://www.reddit.com/r/googlecloud/comments/10lvilj/restricting_the_use_of_primitive_roles_in_gcp/
