---
title: 'gcp-cloud-func-gen1-deprecated: Deprecated 1st Generation Google Cloud Functions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Google Cloud Functions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcp-cloud-func-gen1-deprecated.yaml
biupoc_url: https://poc.biu.life/ti/aHtaZ1lUpqPBwgOkTSLwYIma9sUyABLYuo8fnbiYO8X-4EsJwWA_Y-3c-gmYNmtHMDKhGBXX7SOft_FGXzaQMpKMi10dLLQGlUlsA4ABRh5UOY08dudZ7Tkd_w
references:
- https://docs.cloud.google.com/functions/docs/release-notes
- https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
- https://firebase.google.com/docs/functions/1st-gen/manage-functions-1st
- https://cloud.google.com/functions/pricing-1stgen
- https://docs.cloud.google.com/run/docs/migrate/from-gen1-functions-to-cloud-run
- https://firebase.google.com/docs/functions/2nd-gen-upgrade
- https://www.binadox.com/blog/binadox-article-gcp-function-execution-environment-version/
- https://cloud.google.com/functions/docs/runtime-support
- https://www.herodevs.com/blog-posts/google-app-engine-gen-1-deprecation-what-it-means-and-what-your-options-are
- https://community.genesys.com/discussion/vendor-deprecation-google-cloud-run-functions-1st-gen
---

# gcp-cloud-func-gen1-deprecated: Deprecated 1st Generation Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aHtaZ1lUpqPBwgOkTSLwYIma9sUyABLYuo8fnbiYO8X-4EsJwWA_Y-3c-gmYNmtHMDKhGBXX7SOft_FGXzaQMpKMi10dLLQGlUlsA4ABRh5UOY08dudZ7Tkd_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Google Cloud Functions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that none of your Google Cloud functions are 1st (first) generation functions. 1st generation Google Cloud functions are considered deprecated and no longer receive updates or support, making them less secure, less performant, and lacking in new features compared to newer generations.

## PoC

```yaml
id: gcp-cloud-func-gen1-deprecated

info:
  name: Deprecated 1st Generation Google Cloud Functions
  author: princechaddha
  severity: high
  description: |
    Ensure that none of your Google Cloud functions are 1st (first) generation functions. 1st generation Google Cloud functions are considered deprecated and no longer receive updates or support, making them less secure, less performant, and lacking in new features compared to newer generations.
  impact: |
    Using deprecated 1st generation functions can expose your applications to security vulnerabilities, degrade performance, and miss out on new features provided by newer generations.
  remediation: |
    Migrate all 1st generation Google Cloud functions to newer generation runtimes as recommended by Google to ensure continued support and access to the latest features and security enhancements.
  reference:
    - https://cloud.google.com/functions/docs/migrating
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
      gcloud functions describe $functionName --format="json(environment)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Deprecated 1st Generation function: " + functionName + " in Project: " + projectId'
# digest: 4a0a0047304502210086da9298c287a6dad8e2e2435bc1c7d31f691ccbf2169e471d878ac20baf04d5022036776312a4e1594caa72525f396fd8a7e755c2ac84bc5ea99238256f2c6a2162:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcp-cloud-func-gen1-deprecated-deprecated-1st-generation-google-cloud-functions.yaml`](../../pocs/2025/2025_gcp-cloud-func-gen1-deprecated-deprecated-1st-generation-google-cloud-functions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcp-cloud-func-gen1-deprecated.yaml
- https://docs.cloud.google.com/functions/docs/release-notes
- https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
- https://firebase.google.com/docs/functions/1st-gen/manage-functions-1st
- https://cloud.google.com/functions/pricing-1stgen
- https://docs.cloud.google.com/run/docs/migrate/from-gen1-functions-to-cloud-run
- https://firebase.google.com/docs/functions/2nd-gen-upgrade
- https://www.binadox.com/blog/binadox-article-gcp-function-execution-environment-version/
- https://cloud.google.com/functions/docs/runtime-support
- https://www.herodevs.com/blog-posts/google-app-engine-gen-1-deprecation-what-it-means-and-what-your-options-are
- https://community.genesys.com/discussion/vendor-deprecation-google-cloud-run-functions-1st-gen
