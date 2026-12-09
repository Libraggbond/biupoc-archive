---
title: 'gcloud-api-key-unrestricted: Unrestricted API Key Usage'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-api-key-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/v5lJCS3YAiKzBpkgRIG0ROVOl9swH7NcUmMHJR2lyy__DjNNqgy0fUI9gPRkLJEZa24DktWXCJddpIFdfMk81zLPnOfTTQ
references:
- https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://www.reddit.com/r/webdev/comments/1m5aezf/google_unrestricted_api_key_warning/
- https://stackoverflow.com/questions/59737585/should-i-or-must-i-use-api-key-restrictions-for-a-google-api-key
- https://www.cloudquery.io/blog/gcp-gemini-api-key-audit
- https://oneuptime.com/blog/post/2026-02-17-how-to-secure-api-keys-with-application-and-ip-restrictions-in-gcp/view
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:31c0fd280da445e9a249985fb128d55c
- https://mapsplatform.google.com/resources/blog/google-maps-platform-best-practices-restricting-api-keys/
- https://www.binadox.com/blog/binadox-article-check-for-api-key-application-restrictions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/check-for-api-key-api-restrictions.html
- https://developers.google.com/maps/api-security-best-practices
- https://lcmh.fr/en/articles/2026/google-api-keys-gemini-privilege-escalation-audit-gcloud/
- https://blogs.dsu.edu/digforce/2023/07/27/exploiting-google-maps-unrestricted-api-key/
---

# gcloud-api-key-unrestricted: Unrestricted API Key Usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v5lJCS3YAiKzBpkgRIG0ROVOl9swH7NcUmMHJR2lyy__DjNNqgy0fUI9gPRkLJEZa24DktWXCJddpIFdfMk81zLPnOfTTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the use of Google Cloud API keys is limited to trusted and reliable hosts, HTTP referrers, or applications. An API key application restriction manages the authorization of websites, IP addresses, or Android/iOS mobile applications that can employ your API key. It is crucial that all API keys used in production employ host and application restrictions. By enforcing these restrictions, you can reduce the impact that a compromised API key can have on your applications.

## PoC

```yaml
id: gcloud-api-key-unrestricted

info:
  name: Unrestricted API Key Usage
  author: princechaddha
  severity: medium
  description: |
    Ensure that the use of Google Cloud API keys is limited to trusted and reliable hosts, HTTP referrers, or applications. An API key application restriction manages the authorization of websites, IP addresses, or Android/iOS mobile applications that can employ your API key. It is crucial that all API keys used in production employ host and application restrictions. By enforcing these restrictions, you can reduce the impact that a compromised API key can have on your applications.
  impact: |
    API keys without restrictions can be used unrestrictedly, which might lead to unauthorized access and misuse, potentially exposing sensitive data or services.
  remediation: |
    Apply restrictions to all production API keys to specify the allowed websites, IP addresses, or mobile applications that can use each key, to mitigate potential abuse.
  reference:
    - https://cloud.google.com/docs/authentication/api-keys#restricting_api_keys
  tags: cloud,devops,gcp,gcloud,api-keys,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let uid of iterate(template.uids)){
      set("uid", uid)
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
      gcloud alpha services api-keys list --project $projectId --format="json(uid)"

    extractors:
      - type: json
        name: uids
        internal: true
        json:
          - '.[].uid'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha services api-keys describe $uid --format="json(restrictions)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Unrestricted API Key: " + uid + " in Project: " + projectId'
# digest: 4a0a00473045022100d1751d133cbe1cb508355fb6acc6fb0d51094a8c42db864114772bfce2fd382a022022cb36fbfcf3f8b8ef22cd8a428104f85035cc421437b2e735f221396b39c224:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-api-key-unrestricted-unrestricted-api-key-usage.yaml`](../../pocs/2025/2025_gcloud-api-key-unrestricted-unrestricted-api-key-usage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/api/gcloud-api-key-unrestricted.yaml
- https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://www.reddit.com/r/webdev/comments/1m5aezf/google_unrestricted_api_key_warning/
- https://stackoverflow.com/questions/59737585/should-i-or-must-i-use-api-key-restrictions-for-a-google-api-key
- https://www.cloudquery.io/blog/gcp-gemini-api-key-audit
- https://oneuptime.com/blog/post/2026-02-17-how-to-secure-api-keys-with-application-and-ip-restrictions-in-gcp/view
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:31c0fd280da445e9a249985fb128d55c
- https://mapsplatform.google.com/resources/blog/google-maps-platform-best-practices-restricting-api-keys/
- https://www.binadox.com/blog/binadox-article-check-for-api-key-application-restrictions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudAPI/check-for-api-key-api-restrictions.html
- https://developers.google.com/maps/api-security-best-practices
- https://lcmh.fr/en/articles/2026/google-api-keys-gemini-privilege-escalation-audit-gcloud/
- https://blogs.dsu.edu/digforce/2023/07/27/exploiting-google-maps-unrestricted-api-key/
