---
title: 'gcloud-func-missing-labels: Missing User-Defined Labels in Google Cloud Functions'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloud func
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-missing-labels.yaml
biupoc_url: https://poc.biu.life/ti/KWuibJqzNWJqI9BfzfOIVxfy5OX3wplPaYPp0FAdB3-KwN9mVbAuCvJZCDpJaQQ1TmdbQ7JDAftdahcfoPXWRb9loEf_HYW9_A3VQGpPyKXAPh_Qecvt38D1RzZmnco
references:
- https://github.com/firebase/firebase-functions/issues/1331
- https://issuetracker.google.com/issues/329778316
- https://docs.cloud.google.com/run/docs/configuring/services/labels
- https://stackoverflow.com/questions/68698424/adding-labels-to-google-cloud-functions-trigger-topic-while-deploying-functions
- https://github.com/firebase/firebase-tools/issues/7850
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-resources-that-suppot-labels-have-labels
- https://discuss.google.dev/t/automating-resource-discovery-identifying-untagged-and-unlabeled-assets-with-cloud-asset-inventory/170954
- https://stackoverflow.com/questions/76890122/no-resource-labels-function-name-after-migrate-to-cloud-functions-gen2
---

# gcloud-func-missing-labels: Missing User-Defined Labels in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KWuibJqzNWJqI9BfzfOIVxfy5OX3wplPaYPp0FAdB3-KwN9mVbAuCvJZCDpJaQQ1TmdbQ7JDAftdahcfoPXWRb9loEf_HYW9_A3VQGpPyKXAPh_Qecvt38D1RzZmnco) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloud func
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that user-defined labels are being used to tag, collect, and organize Google Cloud functions within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources.

## PoC

```yaml
id: gcloud-func-missing-labels

info:
  name: Missing User-Defined Labels in Google Cloud Functions
  author: princechaddha
  severity: low
  description: |
    Ensure that user-defined labels are being used to tag, collect, and organize Google Cloud functions within your Google Cloud Platform (GCP) projects. User-defined labels are a lightweight and efficient way to group together related or associated cloud resources.
  impact: |
    Not using labels can lead to challenges in managing, identifying, and organizing resources, potentially increasing the complexity of operations and governance.
  remediation: |
    Define and apply user-defined labels to all Google Cloud functions to enhance resource management capabilities and improve operational efficiency.
  reference:
    - https://cloud.google.com/resource-manager/docs/creating-managing-labels
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionDetail of iterate(template.functions)){
      set("functionName", functionDetail)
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
      gcloud functions list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: functions
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud functions describe $functionName --format="json(labels)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Missing labels for function: " + functionName + " in " + projectId + " project"'
# digest: 4a0a004730450221009067d1e03e4170ee7a43672d9b82b01904b5ac69c5a3194e5f7d9b7722365dae02207f5df45308acb20653a56a1a8321d8feb4f6d9a4cb414be431bea5822becee13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-missing-labels-missing-user-defined-labels-in-google-cloud-functions.yaml`](../../pocs/2025/2025_gcloud-func-missing-labels-missing-user-defined-labels-in-google-cloud-functions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-missing-labels.yaml
- https://github.com/firebase/firebase-functions/issues/1331
- https://issuetracker.google.com/issues/329778316
- https://docs.cloud.google.com/run/docs/configuring/services/labels
- https://stackoverflow.com/questions/68698424/adding-labels-to-google-cloud-functions-trigger-topic-while-deploying-functions
- https://github.com/firebase/firebase-tools/issues/7850
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/ensure-gcp-resources-that-suppot-labels-have-labels
- https://discuss.google.dev/t/automating-resource-discovery-identifying-untagged-and-unlabeled-assets-with-cloud-asset-inventory/170954
- https://stackoverflow.com/questions/76890122/no-resource-labels-function-name-after-migrate-to-cloud-functions-gen2
