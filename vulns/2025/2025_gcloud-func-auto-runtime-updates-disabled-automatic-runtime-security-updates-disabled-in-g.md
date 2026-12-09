---
title: 'gcloud-func-auto-runtime-updates-disabled: Automatic Runtime Security Updates Disabled in Google Cloud Functions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud Functions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-auto-runtime-updates-disabled.yaml
biupoc_url: https://poc.biu.life/ti/RLJ3mr4_QotlOSWGGSjKBayzYon6utIWKXHOOMJFxMfYhWyFaW8MEwgZM81t_aZQpreEWy9LBzqJzdBr9NUbgVRXxEsFD7euWDW-ylh9VqcUuiO0Bhcw1wE6k2qJlR4nEodSqKOo3kCIWJENHSsP_w9c8Q
references:
- https://docs.cloud.google.com/functions/docs/securing/execution-environment-security
- https://docs.cloud.google.com/run/docs/configuring/services/automatic-base-image-updates
- https://cloud.google.com/functions/docs/securing/execution-environment-security
- https://stackoverflow.com/questions/78815115/automatic-security-update-of-google-cloud-function-images
- https://support.sendsafely.com/hc/en-us/articles/38074860727309-Updating-Node-js-Runtime-for-Google-Cloud-Run-Functions
- https://docs.cloud.google.com/functions/docs/release-notes
- https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-func-auto-runtime-updates-disabled: Automatic Runtime Security Updates Disabled in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RLJ3mr4_QotlOSWGGSjKBayzYon6utIWKXHOOMJFxMfYhWyFaW8MEwgZM81t_aZQpreEWy9LBzqJzdBr9NUbgVRXxEsFD7euWDW-ylh9VqcUuiO0Bhcw1wE6k2qJlR4nEodSqKOo3kCIWJENHSsP_w9c8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud Functions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that automatic runtime security updates are enabled for your Google Cloud functions in order to keep the functions secure and protected against vulnerabilities without manual intervention.

## PoC

```yaml
id: gcloud-func-auto-runtime-updates-disabled

info:
  name: Automatic Runtime Security Updates Disabled in Google Cloud Functions
  author: princechaddha
  severity: medium
  description: |
    Ensure that automatic runtime security updates are enabled for your Google Cloud functions in order to keep the functions secure and protected against vulnerabilities without manual intervention.
  impact: |
    Having automatic runtime security updates disabled can expose Google Cloud functions to vulnerabilities which could be mitigated by timely updates.
  remediation: |
    Enable automatic runtime security updates for each Google Cloud function by setting the `serviceConfig.minInstanceCount` to a non-null value, ensuring functions are automatically updated with the latest security patches.
  reference:
    - https://cloud.google.com/functions/docs/securing/managing-security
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
          - '"Automatic Runtime Security Updates Disabled in function: " + functionName + " in Project: " + projectId'
# digest: 4b0a00483046022100f41be90788c213768a91b9c804665007a6c775591d782d20231cd9998493e0e0022100b4216a242eded9560fcb101e7f96643795aa055c7fe359c346a82eca90de74cb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-auto-runtime-updates-disabled-automatic-runtime-security-updates-disabled-in-g.yaml`](../../pocs/2025/2025_gcloud-func-auto-runtime-updates-disabled-automatic-runtime-security-updates-disabled-in-g.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-auto-runtime-updates-disabled.yaml
- https://docs.cloud.google.com/functions/docs/securing/execution-environment-security
- https://docs.cloud.google.com/run/docs/configuring/services/automatic-base-image-updates
- https://cloud.google.com/functions/docs/securing/execution-environment-security
- https://stackoverflow.com/questions/78815115/automatic-security-update-of-google-cloud-function-images
- https://support.sendsafely.com/hc/en-us/articles/38074860727309-Updating-Node-js-Runtime-for-Google-Cloud-Run-Functions
- https://docs.cloud.google.com/functions/docs/release-notes
- https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
