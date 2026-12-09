---
title: 'gcloud-filestore-deletion-protection-disabled: Filestore Instance Deletion Protection Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-filestore
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-deletion-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/VJ3rqRc7DspwTaENa41vIaXSpMxOZ9HJrjhNKHfGBRWNF-QpC2t8cX8Zw3CsjDpSnIWE9b5pROlC9msJJ5gnDGDflko6sNhtKDw73tLwcU4aBsApY9D4V_KutIIIBUM7
references:
- https://docs.cloud.google.com/filestore/docs/deletion-protection
- https://docs.cloud.google.com/filestore/docs/deleting-instances
- https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/filestore_instance
- https://cloud.google.com/filestore/docs/create-custom-constraints
---

# gcloud-filestore-deletion-protection-disabled: Filestore Instance Deletion Protection Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VJ3rqRc7DspwTaENa41vIaXSpMxOZ9HJrjhNKHfGBRWNF-QpC2t8cX8Zw3CsjDpSnIWE9b5pROlC9msJJ5gnDGDflko6sNhtKDw73tLwcU4aBsApY9D4V_KutIIIBUM7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-filestore
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Filestore instances have Deletion Protection feature enabled in order to protect them from being accidentally deleted. With the Deletion Protection safety feature enabled, your Filestore instances are guaranteed to be protected from accidental deletion, ensuring your data remains safe.

## PoC

```yaml
id: gcloud-filestore-deletion-protection-disabled

info:
  name: Filestore Instance Deletion Protection Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Filestore instances have Deletion Protection feature enabled in order to protect them from being accidentally deleted. With the Deletion Protection safety feature enabled, your Filestore instances are guaranteed to be protected from accidental deletion, ensuring your data remains safe.
  impact: |
    Without deletion protection, Filestore instances could be accidentally or maliciously deleted through the console, CLI, or API calls, leading to data loss and service disruption.
  remediation: |
    Enable deletion protection for your Filestore instances using the 'gcloud filestore instances update' command with the '--deletion-protection' flag or through the Google Cloud Console.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/Filestore/enable-deletion-protection.html
    - https://cloud.google.com/filestore/docs/prevent-deletion
  tags: cloud,devops,gcp,gcloud,filestore,security,deletion-protection,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let instance of iterate(template.instances)){
      set("instanceName", instance.name)
      code(3)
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
      gcloud filestore instances list --project $projectId --format="json"

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud filestore instances describe $instanceName --format="json(deletionProtectionEnabled)"

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Filestore instance " + instanceName + " in project " + projectId + " does not have deletion protection enabled"'
# digest: 490a0046304402201f1c070c1098bf7fa609ca22c7dc6a9f43fcbefc3927c4651db7b6d2ec0aef8602201e6e829d477893c68f25c7c8281a12c671e80f6d8f28f57c4d7b6436ac169d31:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-filestore-deletion-protection-disabled-filestore-instance-deletion-protection-not-e.yaml`](../../pocs/2025/2025_gcloud-filestore-deletion-protection-disabled-filestore-instance-deletion-protection-not-e.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/filestore/gcloud-filestore-deletion-protection-disabled.yaml
- https://docs.cloud.google.com/filestore/docs/deletion-protection
- https://docs.cloud.google.com/filestore/docs/deleting-instances
- https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/filestore_instance
- https://cloud.google.com/filestore/docs/create-custom-constraints
