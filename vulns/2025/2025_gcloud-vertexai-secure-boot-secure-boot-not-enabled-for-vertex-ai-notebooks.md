---
title: 'gcloud-vertexai-secure-boot: Secure Boot Not Enabled for Vertex AI Notebooks'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-vertexai-secure-boot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-secure-boot.yaml
biupoc_url: https://poc.biu.life/ti/B_36TL73SYw-yAhwgjDFtJfRzo5Noxa0JyBqe1S6QnQwhB_Cb1Zg4oQFWubRJ3fSIojPJjZSQ42mygCglgy6xeNJf8qD45KdhLx0ho1ZUWPZm3J-aIct-w
references:
- https://stackoverflow.com/questions/73838593/cgp-vertex-ai-notebook-turn-on-secure-boot
- https://cloud.google.com/blog/products/identity-security/how-to-enable-secure-boot-for-your-ai-workloads
- https://www.binadox.com/blog/binadox-article-enable-secure-boot/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://github.com/hashicorp/terraform-provider-google/issues/17002
- https://medium.com/google-cloud/how-to-secure-vertex-ai-in-2026-the-minimum-security-baseline-for-generative-ai-on-google-cloud-cf7982b9ed7a
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-127
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-vertexai-secure-boot: Secure Boot Not Enabled for Vertex AI Notebooks

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B_36TL73SYw-yAhwgjDFtJfRzo5Noxa0JyBqe1S6QnQwhB_Cb1Zg4oQFWubRJ3fSIojPJjZSQ42mygCglgy6xeNJf8qD45KdhLx0ho1ZUWPZm3J-aIct-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-vertexai-secure-boot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Secure Boot security feature is enabled for your Vertex AI notebook instances in order to protect them against malware and rootkits. Secure Boot helps ensure that the system runs only authentic software by verifying the digital signature of all boot components, and halts the boot process if the signature verification fails. Secure Boot is disabled by default because of the third-party unsigned kernel modules that can't be loaded when the feature is enabled.

## PoC

```yaml
id: gcloud-vertexai-secure-boot

info:
  name: Secure Boot Not Enabled for Vertex AI Notebooks
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Secure Boot security feature is enabled for your Vertex AI notebook instances in order to protect them against malware and rootkits. Secure Boot helps ensure that the system runs only authentic software by verifying the digital signature of all boot components, and halts the boot process if the signature verification fails. Secure Boot is disabled by default because of the third-party unsigned kernel modules that can't be loaded when the feature is enabled.
  impact: |
    Without Secure Boot enabled, notebook instances may be vulnerable to boot-level and kernel-level malware, including rootkits. This could allow unauthorized or malicious code to execute during the boot process.
  remediation: |
    Enable Secure Boot for Vertex AI notebook instances using the 'gcloud workbench instances update' command with --shielded-secure-boot flag set to true. Note that instances must be stopped before updating this configuration.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/VertexAI/enable-secure-boot.html
    - https://cloud.google.com/vertex-ai/docs/workbench/user-managed/manage-instance
  tags: cloud,devops,gcp,gcloud,vertexai,security,secure-boot,gcp-cloud-config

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
      gcloud workbench instances describe tm-vertex-ai-notebook-instance --location=us-central1-a --project=$projectId --format="yaml(gceSetup.shieldedInstanceConfig.enableSecureBoot)"

    matchers:
      - type: word
        words:
          - "shieldedInstanceConfig: {}"

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has Vertex AI notebook instances without Secure Boot enabled"'
# digest: 4b0a0048304602210082e89eb94bc0d7ab464530e9adc73c736fa580813fb37e4c135b491da8598f13022100e361b6ec75ffff463f72c5ab9af82594fa3bac07639c3147ede1fa6c2374cb6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-vertexai-secure-boot-secure-boot-not-enabled-for-vertex-ai-notebooks.yaml`](../../pocs/2025/2025_gcloud-vertexai-secure-boot-secure-boot-not-enabled-for-vertex-ai-notebooks.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vertexai/gcloud-vertexai-secure-boot.yaml
- https://stackoverflow.com/questions/73838593/cgp-vertex-ai-notebook-turn-on-secure-boot
- https://cloud.google.com/blog/products/identity-security/how-to-enable-secure-boot-for-your-ai-workloads
- https://www.binadox.com/blog/binadox-article-enable-secure-boot/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/VertexAI/
- https://github.com/hashicorp/terraform-provider-google/issues/17002
- https://medium.com/google-cloud/how-to-secure-vertex-ai-in-2026-the-minimum-security-baseline-for-generative-ai-on-google-cloud-cf7982b9ed7a
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-127
- https://nuclei-templates.com/vulnerability/dast/
