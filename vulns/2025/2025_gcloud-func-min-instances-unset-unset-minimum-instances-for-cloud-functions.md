---
title: 'gcloud-func-min-instances-unset: Unset Minimum Instances for Cloud Functions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud func min instances unset
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-min-instances-unset.yaml
biupoc_url: https://poc.biu.life/ti/B4W0IpvADmFWuTTY3rvwTBgvvBji24lpTt5WD9ARmXRRuDhtsOuXb9DrVhEuDaddp30Iq1Ba_F3HkFlG_lgKphbMoUBK83TC6-V6WhauNfPtKk6CiwLFnA
references:
- https://cve.imfht.com/poc_detail/62ce72e4b2ce2508bde0b425a12f68f0d0c7c7aa
- https://docs.cloud.google.com/run/docs/configuring/min-instances
- https://cloud.google.com/functions/docs/configuring/min-instances
- https://firebase.google.com/docs/functions/manage-functions
- https://cloud.google.com/blog/products/serverless/cloud-functions-supports-min-instances
- https://praneethreddybilakanti.medium.com/configuration-of-cloud-functions-2nd-gen-51a52bce86f1
- https://firebase.google.com/docs/functions/tips
- https://stackoverflow.com/questions/69717844/firebase-cloud-functions-min-instances-setting-seems-to-be-ignored
- https://github.com/kelseyhightower/cloud-functions-min-instances-tutorial
---

# gcloud-func-min-instances-unset: Unset Minimum Instances for Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B4W0IpvADmFWuTTY3rvwTBgvvBji24lpTt5WD9ARmXRRuDhtsOuXb9DrVhEuDaddp30Iq1Ba_F3HkFlG_lgKphbMoUBK83TC6-V6WhauNfPtKk6CiwLFnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud func min instances unset
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To minimize cold start latency and enhance performance, ensure that your Google Cloud Functions have a sufficient number of warm instances configured.

## PoC

```yaml
id: gcloud-func-min-instances-unset

info:
  name: Unset Minimum Instances for Cloud Functions
  author: princechaddha
  severity: medium
  description: |
    To minimize cold start latency and enhance performance, ensure that your Google Cloud Functions have a sufficient number of warm instances configured.
  impact: |
    Not setting a minimum number of instances for Google Cloud functions can result in potential cold start delays and degraded performance, especially for critical or latency-sensitive functions.
  remediation: |
    Configure the serviceConfig.minInstanceCount parameter for your Google Cloud Functions to an appropriate value that suits your workload demands.
  reference:
    - https://cloud.google.com/functions/docs/scaling#setting_a_minimum_number_of_instances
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
      gcloud functions describe $functionName --format="json(serviceConfig.minInstanceCount)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Minimum Instances not configured for function: " + functionName + " in " + projectId + " project"'
# digest: 4a0a0047304502207b15e888724a1775d166f4d95b30cc734beb8bb8ba06aa18fd3f1a4103b597ca022100ad28c25adefc1443d4d79d24b113bb3f989f4c470674804b8928c305c5dc5e40:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-min-instances-unset-unset-minimum-instances-for-cloud-functions.yaml`](../../pocs/2025/2025_gcloud-func-min-instances-unset-unset-minimum-instances-for-cloud-functions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-min-instances-unset.yaml
- https://cve.imfht.com/poc_detail/62ce72e4b2ce2508bde0b425a12f68f0d0c7c7aa
- https://docs.cloud.google.com/run/docs/configuring/min-instances
- https://cloud.google.com/functions/docs/configuring/min-instances
- https://firebase.google.com/docs/functions/manage-functions
- https://cloud.google.com/blog/products/serverless/cloud-functions-supports-min-instances
- https://praneethreddybilakanti.medium.com/configuration-of-cloud-functions-2nd-gen-51a52bce86f1
- https://firebase.google.com/docs/functions/tips
- https://stackoverflow.com/questions/69717844/firebase-cloud-functions-min-instances-setting-seems-to-be-ignored
- https://github.com/kelseyhightower/cloud-functions-min-instances-tutorial
