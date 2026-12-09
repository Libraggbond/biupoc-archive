---
title: 'gcloud-cdn-origin-auth-unconfigured: Unconfigured Cloud CDN Origin Authentication'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Cloud CDN
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-origin-auth-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/Ze-ygdO9N1UyAuFBbSR4ryb8SpaczlWtYXALdrBQK5UPcRDG7ti0KDzjUK-EOTPsoWB9WkP4F75GMHEYs4ea4bMKvNPr_CmobjxN3pWnyLXKq9ZPMM0KlbzF
references:
- https://docs.cloud.google.com/cdn/docs/configure-private-origin-authentication
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-authentication.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-private-origin-authentication-for-s3-compatible-backends-with-google-cloud-cdn/view
- https://www.binadox.com/blog/binadox-article-cloud-cdn-authentication/
- https://docs.cloud.google.com/cdn/docs/authenticate-content
- https://cve.imfht.com/poc_detail/5515632c1ac454ade488c11e430a1672526efecd
- https://medium.com/google-cloud/delivering-private-gcs-content-via-gcp-cloud-cdn-using-hmac-authentication-7d8c210e5f33
- https://cloud.google.com/cdn/docs/custom-origins-overview
---

# gcloud-cdn-origin-auth-unconfigured: Unconfigured Cloud CDN Origin Authentication

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ze-ygdO9N1UyAuFBbSR4ryb8SpaczlWtYXALdrBQK5UPcRDG7ti0KDzjUK-EOTPsoWB9WkP4F75GMHEYs4ea4bMKvNPr_CmobjxN3pWnyLXKq9ZPMM0KlbzF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Cloud CDN
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cloud CDN origins are configured to authenticate access to the content available at backend (backend buckets or backend services) using signed cookies and signed URLs. Signed cookies and URLs are designed to prevent unauthorized users from bypassing the authentication process and accessing sensitive information.

## PoC

```yaml
id: gcloud-cdn-origin-auth-unconfigured

info:
  name: Unconfigured Cloud CDN Origin Authentication
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cloud CDN origins are configured to authenticate access to the content available at backend (backend buckets or backend services) using signed cookies and signed URLs. Signed cookies and URLs are designed to prevent unauthorized users from bypassing the authentication process and accessing sensitive information.
  impact: |
    If Cloud CDN origins are not properly configured with signed cookies and signed URLs, it could lead to unauthorized access and potential exposure of sensitive information. This configuration is essential for maintaining the security and integrity of content delivery.
  remediation: |
    Configure your Cloud CDN origins to use signed cookies and URLs by adding signed request keys to your backend services. This will enforce authentication on CDN-cached content, preventing unauthorized access.
  reference:
    - https://cloud.google.com/cdn/docs/using-signed-urls
  tags: cloud,devops,gcp,gcloud,cloud-cdn,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let backendService of iterate(template.backendServices)){
      set("backendServiceName", backendService)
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
      gcloud compute backend-services list --global --project $projectId --format="json(name,enableCDN)"

    extractors:
      - type: json
        name: backendServices
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute backend-services describe $backendServiceName --global --format="json(cdnPolicy.signedUrlKeyNames)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Unconfigured Cloud CDN Origin Authentication: " + backendServiceName + " in Project: " + projectId'
# digest: 4a0a00473045022019bda07807eb922316b8d39af34b048276477aa10516e5f33bdd63513d0283ab022100add40bcc817cd9335b7b92320421beb717427a50977069b0b7411e8ae3afdd8b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-cdn-origin-auth-unconfigured-unconfigured-cloud-cdn-origin-authentication.yaml`](../../pocs/2025/2025_gcloud-cdn-origin-auth-unconfigured-unconfigured-cloud-cdn-origin-authentication.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-origin-auth-unconfigured.yaml
- https://docs.cloud.google.com/cdn/docs/configure-private-origin-authentication
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-authentication.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-private-origin-authentication-for-s3-compatible-backends-with-google-cloud-cdn/view
- https://www.binadox.com/blog/binadox-article-cloud-cdn-authentication/
- https://docs.cloud.google.com/cdn/docs/authenticate-content
- https://cve.imfht.com/poc_detail/5515632c1ac454ade488c11e430a1672526efecd
- https://medium.com/google-cloud/delivering-private-gcs-content-via-gcp-cloud-cdn-using-hmac-authentication-7d8c210e5f33
- https://cloud.google.com/cdn/docs/custom-origins-overview
