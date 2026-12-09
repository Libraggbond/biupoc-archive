---
title: 'gcloud-cdn-ssl-enforcement: Cloud CDN SSL/TLS Not Enforced'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud cdn
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-ssl-enforcement.yaml
biupoc_url: https://poc.biu.life/ti/XcHhbBrrF-TDvHo_8g8Pln1B4GfotgDICAtTVncx10sMGQGXe7dIjRlrfKl_gr35u-n5KGJFMPcWy8TQyO6ZMCq_r889A4IFqvtZTQ
references:
- https://cve.imfht.com/poc_detail/be5f5b6e2bf911a1a2a009b07de421e21f41dc32
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-service-tls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-bucket-tls.html
- https://cloud.google.com/cdn
- https://docs.cloud.google.com/media-cdn/docs/ssl-certificates
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/troubleshooting
---

# gcloud-cdn-ssl-enforcement: Cloud CDN SSL/TLS Not Enforced

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XcHhbBrrF-TDvHo_8g8Pln1B4GfotgDICAtTVncx10sMGQGXe7dIjRlrfKl_gr35u-n5KGJFMPcWy8TQyO6ZMCq_r889A4IFqvtZTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud cdn
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud CDN backend bucket origins enforce HTTPS using SSL/TLS certificates in order to handle encrypted traffic. This helps to protect the integrity and confidentiality of the transmitted information.

## PoC

```yaml
id: gcloud-cdn-ssl-enforcement

info:
  name: Cloud CDN SSL/TLS Not Enforced
  author: princechaddha
  severity: medium
  description: |
    Ensure that Google Cloud CDN backend bucket origins enforce HTTPS using SSL/TLS certificates in order to handle encrypted traffic. This helps to protect the integrity and confidentiality of the transmitted information.
  impact: |
    Not enforcing HTTPS can expose data to interception or alteration during transmission, compromising data confidentiality and integrity.
  remediation: |
    Configure SSL/TLS certificates for Cloud CDN backend bucket origins and ensure all traffic is served over HTTPS by adjusting the forwarding rules and url-maps.
  reference:
    - https://cloud.google.com/cdn/docs/using-https
  tags: cloud,devops,gcp,gcloud,cloud-cdn,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMap of iterate(template.urlMaps)){
      set("urlMapName", urlMap.name)
      set("defaultService", urlMap.defaultService)
      code(3)
      for(let forwardingRule of iterate(template.forwardingRules)){
        set("forwardingRuleName", forwardingRule)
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
      gcloud compute url-maps list --project $projectId --format="json(name,defaultService)"

    extractors:
      - type: json
        name: urlMaps
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute forwarding-rules list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: forwardingRules
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute forwarding-rules describe $forwardingRuleName --project $projectId --global --format="value(portRange)"

    matchers:
      - type: word
        words:
          - '80-80'

    extractors:
      - type: dsl
        dsl:
          - '"SSL/TLS not enforced on Cloud CDN backend bucket origin: " + defaultService + " via URL map: " + urlMapName + " in Project: " + projectId'
# digest: 4a0a0047304502200ba02ce144420070756cbf207f65eed69dce4d8fa833b734d7062c42174dca2f022100faca1ece34716d82c0c693eb741dc4c9589c8d88697c9ac5ca29b8f08c0d090a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-cdn-ssl-enforcement-cloud-cdn-ssl-tls-not-enforced.yaml`](../../pocs/2025/2025_gcloud-cdn-ssl-enforcement-cloud-cdn-ssl-tls-not-enforced.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-cdn-ssl-enforcement.yaml
- https://cve.imfht.com/poc_detail/be5f5b6e2bf911a1a2a009b07de421e21f41dc32
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-service-tls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/cloud-cdn-bucket-tls.html
- https://cloud.google.com/cdn
- https://docs.cloud.google.com/media-cdn/docs/ssl-certificates
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/troubleshooting
