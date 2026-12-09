---
title: 'gcp-func-default-svc-acc: Google Cloud Functions Using Default Service Account'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud Functions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcp-func-default-svc-acc.yaml
biupoc_url: https://poc.biu.life/ti/1jWnDH5OZ1N1FXhRLWrPrVnU8hHCYdlVreU0HLrlFO-9dvxDgelpgBM_GB8sTSJXjN17T_NIrUaG8wdoW4uN0a_Urf1IeWXMKaOSMaienJoYIdjTRHmad2HYjKWwioBW
references:
- https://docs.cloud.google.com/functions/docs/concepts/iam
- https://www.binadox.com/blog/binadox-article-cloud-function-default-service-account/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cloud-functions-to-use-a-custom-service-account-instead-of-the-default/view
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://docs.cloud.google.com/functions/docs/securing/function-identity
- https://orca.security/resources/blog/lateral-movement-google-cloud-default-service-account/
- https://medium.com/@jasonadyke/overview-of-google-cloud-function-identities-36633a746c1b
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://cve.imfht.com/poc_detail/c4d0e1c40a9f64bfbfe7960349e88ac4b1e9aeb8
---

# gcp-func-default-svc-acc: Google Cloud Functions Using Default Service Account

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1jWnDH5OZ1N1FXhRLWrPrVnU8hHCYdlVreU0HLrlFO-9dvxDgelpgBM_GB8sTSJXjN17T_NIrUaG8wdoW4uN0a_Urf1IeWXMKaOSMaienJoYIdjTRHmad2HYjKWwioBW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud Functions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud functions are configured to use user-managed service accounts instead of the default service account managed by Google Cloud in order to follow the Principle of Least Privilege (POLP) and enhance the security posture of your functions.

## PoC

```yaml
id: gcp-func-default-svc-acc

info:
  name: Google Cloud Functions Using Default Service Account
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud functions are configured to use user-managed service accounts instead of the default service account managed by Google Cloud in order to follow the Principle of Least Privilege (POLP) and enhance the security posture of your functions.
  impact: |
    Using default service accounts can grant more permissions than required to your functions, violating the Principle of Least Privilege and increasing security risks.
  remediation: |
    Configure your Google Cloud functions to use user-managed service accounts that have only the permissions necessary for the function to operate.
  reference:
    - https://cloud.google.com/functions/docs/securing/managing-access-iam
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
      gcloud functions describe $functionName --format="value(serviceConfig.serviceAccountEmail)"

    matchers:
      - type: word
        words:
          - '@appspot.gserviceaccount.com'
          - '@developer.gserviceaccount.com'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Default Service Account used in function: " + functionName + " in " + projectId + " project"'
# digest: 4a0a0047304502207fc6a953b87cb78ff44c19096ded2962ce2b34b8f899da6e3c028c21ed62e080022100abe481b531bf4d078a50657118954d54ced272d83f731725c10a25d24b946975:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcp-func-default-svc-acc-google-cloud-functions-using-default-service-account.yaml`](../../pocs/2025/2025_gcp-func-default-svc-acc-google-cloud-functions-using-default-service-account.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcp-func-default-svc-acc.yaml
- https://docs.cloud.google.com/functions/docs/concepts/iam
- https://www.binadox.com/blog/binadox-article-cloud-function-default-service-account/
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cloud-functions-to-use-a-custom-service-account-instead-of-the-default/view
- https://securitylabs.datadoghq.com/articles/google-cloud-default-service-accounts/
- https://docs.cloud.google.com/functions/docs/securing/function-identity
- https://orca.security/resources/blog/lateral-movement-google-cloud-default-service-account/
- https://medium.com/@jasonadyke/overview-of-google-cloud-function-identities-36633a746c1b
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://cve.imfht.com/poc_detail/c4d0e1c40a9f64bfbfe7960349e88ac4b1e9aeb8
