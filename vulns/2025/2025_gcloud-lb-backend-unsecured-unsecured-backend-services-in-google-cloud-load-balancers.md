---
title: 'gcloud-lb-backend-unsecured: Unsecured Backend Services in Google Cloud Load Balancers'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud lb backend unsecured
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-lb-backend-unsecured.yaml
biupoc_url: https://poc.biu.life/ti/vA6vV3Dz0pl5BJ-DxcLzWNgF2QzKQAvBxH44gmEituRZvIhkHIze08_7J3jjMBDvOA9M7rAKvgs0GPJhr0dfywNMoh1T_L8cgWtq_N48zA28ij9m_Q3YDjos3TLoGr0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-lb-backend-unsecured.yaml
- https://cve.imfht.com/poc_detail/90f5ce014abb99b1f4d04ba64e5b8af14012eb74
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/load-balancing/docs/backend-service
- https://www.binadox.com/blog/binadox-article-cloud-load-balancing-backend-security-edge-policy/
---

# gcloud-lb-backend-unsecured: Unsecured Backend Services in Google Cloud Load Balancers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vA6vV3Dz0pl5BJ-DxcLzWNgF2QzKQAvBxH44gmEituRZvIhkHIze08_7J3jjMBDvOA9M7rAKvgs0GPJhr0dfywNMoh1T_L8cgWtq_N48zA28ij9m_Q3YDjos3TLoGr0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud lb backend unsecured
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the backend services associated with your Google Cloud load balancers are protected with edge security policies provided by the Cloud Armor service in order to shield your backend services from a range of potential attacks. Edge security policies let you control access to your cloud resources at the Google Cloud Platform (GCP) network edge.

## PoC

```yaml
id: gcloud-lb-backend-unsecured

info:
  name: Unsecured Backend Services in Google Cloud Load Balancers
  author: princechaddha
  severity: medium
  description: |
    Ensure that the backend services associated with your Google Cloud load balancers are protected with edge security policies provided by the Cloud Armor service in order to shield your backend services from a range of potential attacks. Edge security policies let you control access to your cloud resources at the Google Cloud Platform (GCP) network edge.
  impact: |
    Without edge security policies, backend services are vulnerable to a variety of network-based attacks, which can compromise data integrity and availability.
  remediation: |
    Attach an edge security policy to your backend services via the Google Cloud Console or using the Cloud Armor APIs to enhance security at your network's edge.
  reference:
    - https://cloud.google.com/armor/docs/security-policy-overview
  tags: cloud,devops,gcp,gcloud,google-cloud-load-balancer,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMapName of iterate(template.urlMaps)){
      set("urlMapName", urlMapName)
      code(3)
      for(let backendService of iterate(template.backendServices)){
        set("backendService", backendService)
        code(4)
      }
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
      gcloud compute url-maps list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: urlMaps
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute url-maps describe $urlMapName --format="json(defaultService)"

    extractors:
      - type: json
        name: backendServices
        internal: true
        json:
          - '.defaultService'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute backend-services describe $backendService --format="json(securityPolicy)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Unsecured Backend Service " + backendService + " for URL Map " + urlMapName + " in Project " + projectId'
# digest: 490a004630440220279358e65ac5b963edec13c94cb6c092c5cd7bb5efc2d6556cf1a14174d428060220347ee3311f47662b5d3cdf9870d49478b018f98ddf6703f283187f7878c26d69:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-lb-backend-unsecured-unsecured-backend-services-in-google-cloud-load-balancers.yaml`](../../pocs/2025/2025_gcloud-lb-backend-unsecured-unsecured-backend-services-in-google-cloud-load-balancers.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-lb-backend-unsecured.yaml
- https://cve.imfht.com/poc_detail/90f5ce014abb99b1f4d04ba64e5b8af14012eb74
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/load-balancing/docs/backend-service
- https://www.binadox.com/blog/binadox-article-cloud-load-balancing-backend-security-edge-policy/
