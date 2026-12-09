---
title: 'gcloud-security-center-api-disabled: Security Command Center API Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-security-center-api-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-security-center-api-disabled.yaml
biupoc_url: https://poc.biu.life/ti/u3yH9B7sFyeCip3DFnuDkOvK6wARNrlppVHArsAsMwQrtwdshmGf14Tw47bMnS8qwxUUfus9OVR1mu8JxWUodqWorVBxCaqahm07WSarXyAVrPEj
references:
- https://docs.cloud.google.com/security-command-center/docs/findings/threats/yl2-service-api-disabled
- https://www.binadox.com/blog/binadox-article-enable-security-command-center-api/
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-security-command-center-premium-tier-in-google-cloud/view
- https://github.com/hashicorp/terraform-provider-google/issues/10534
- https://stackoverflow.com/questions/63303984/google-cloud-security-command-center-doesnt-allow-me-to-enter
---

# gcloud-security-center-api-disabled: Security Command Center API Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u3yH9B7sFyeCip3DFnuDkOvK6wARNrlppVHArsAsMwQrtwdshmGf14Tw47bMnS8qwxUUfus9OVR1mu8JxWUodqWorVBxCaqahm07WSarXyAVrPEj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-security-center-api-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To access historical security findings and asset data in Security Command Center, ensure that the Security Command Center API is enabled within your Google Cloud account. If the API is not enabled, certain security features and monitoring capabilities will be unavailable.

## PoC

```yaml
id: gcloud-security-center-api-disabled

info:
  name: Security Command Center API Disabled
  author: princechaddha
  severity: high
  description: |
    To access historical security findings and asset data in Security Command Center, ensure that the Security Command Center API is enabled within your Google Cloud account. If the API is not enabled, certain security features and monitoring capabilities will be unavailable.
  impact: |
    Disabling the Security Command Center API may limit visibility and control over security threats, leading to potential vulnerabilities and undetected risks within Google Cloud environments.
  remediation: |
    Enable the Security Command Center API for each Google Cloud project to maintain proper security monitoring and threat detection capabilities. This can be done through the Google Cloud Console or using the `gcloud services enable securitycenter.googleapis.com` command.
  reference:
    - https://cloud.google.com/security-command-center/docs/reference/rest
  tags: cloud,devops,gcp,gcloud,security-center,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud services list --project $projectId --enabled --filter="name:securitycenter.googleapis.com" --format="json"

    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - '"Security Command Center API is not enabled in Project: " + projectId'
# digest: 490a0046304402205fea2a2e299a52eb546969bd6614f8700c6998c55466aa365d9ccd4075587d6b02204484e1f2e8d8006c0a73a607a0b0b2d522950ab551a33fe17e1cb27e565996e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-security-center-api-disabled-security-command-center-api-disabled.yaml`](../../pocs/2025/2025_gcloud-security-center-api-disabled-security-command-center-api-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-security-center-api-disabled.yaml
- https://docs.cloud.google.com/security-command-center/docs/findings/threats/yl2-service-api-disabled
- https://www.binadox.com/blog/binadox-article-enable-security-command-center-api/
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-security-command-center-premium-tier-in-google-cloud/view
- https://github.com/hashicorp/terraform-provider-google/issues/10534
- https://stackoverflow.com/questions/63303984/google-cloud-security-command-center-doesnt-allow-me-to-enter
