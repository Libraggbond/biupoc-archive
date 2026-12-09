---
title: 'gcloud-approved-external-lb: Unapproved External Load Balancers in Google Cloud Projects'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-approved-external-lb.yaml
biupoc_url: https://poc.biu.life/ti/Jz1eS_OfC8aBc9MK-poAvE6iOUWUXHpM5FFPBHlIyj4K_CP97dq508KgQS6u-fZkn41ic82sAru_FvRiwAWOnGpGQH174LXlbxw88NS1ld-SwnYqPro4pb678cUkhKF-UblX
references:
- https://www.binadox.com/blog/binadox-article-approved-external-load-balancers/
- https://www.binadox.com/blog/binadox-article-restrict-load-balancer-creation-based-on-type/
---

# gcloud-approved-external-lb: Unapproved External Load Balancers in Google Cloud Projects

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jz1eS_OfC8aBc9MK-poAvE6iOUWUXHpM5FFPBHlIyj4K_CP97dq508KgQS6u-fZkn41ic82sAru_FvRiwAWOnGpGQH174LXlbxw88NS1ld-SwnYqPro4pb678cUkhKF-UblX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your web applications are using only approved external load balancers to comply with your organization's security and industry requirements. Using unapproved load balancers could expose your applications to vulnerabilities. The approved load balancers must be defined in the conformity rule settings, in the Trend Cloud One™ – Conformity account console.

## PoC

```yaml
id: gcloud-approved-external-lb

info:
  name: Unapproved External Load Balancers in Google Cloud Projects
  author: princechaddha
  severity: medium
  description: |
    Ensure that your web applications are using only approved external load balancers to comply with your organization's security and industry requirements. Using unapproved load balancers could expose your applications to vulnerabilities. The approved load balancers must be defined in the conformity rule settings, in the Trend Cloud One™ – Conformity account console.
  impact: |
    Using unapproved load balancers can expose web applications to potential security vulnerabilities.
  remediation: |
    Ensure all used external load balancers are approved in the Trend Cloud One™ – Conformity account console. Replace unapproved load balancers with approved ones.
  reference:
    - https://cloud.google.com/load-balancing/docs
  tags: cloud,devops,gcp,gcloud,google-cloud-load-balancing,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMap of iterate(template.urlMaps)){
      set("urlMap", urlMap)
      code(3)
      for(let targetHttpProxy of iterate(template.targetHttpProxies)){
        set("targetHttpProxy", targetHttpProxy)
        code(4)
        for(let forwardingRule of iterate(template.forwardingRules)){
          code(5)
        }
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
      gcloud compute target-http-proxies list --project $projectId --format="json(name,urlMap)"

    extractors:
      - type: json
        name: targetHttpProxies
        internal: true
        json:
          - '.[] | {name: .name, urlMap: .urlMap}'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute forwarding-rules list --project $projectId --format="json(name,loadBalancingScheme,target)"

    matchers:
      - type: word
        words:
          - 'EXTERNAL_MANAGED'

    extractors:
      - type: dsl
        dsl:
          - '"Unapproved External Load Balancer in project: " + projectId + ", Load Balancer: " + name'
# digest: 490a0046304402202401bdf94f9f0a0cc821d3357a418a63ac6b9f0c3df3465abd39b2e77735334202200e58b2372d24827da28cb6609997e0b799b1ee123cf6fee492753da907c2b096:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-approved-external-lb-unapproved-external-load-balancers-in-google-cloud-projects.yaml`](../../pocs/2025/2025_gcloud-approved-external-lb-unapproved-external-load-balancers-in-google-cloud-projects.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-approved-external-lb.yaml
- https://www.binadox.com/blog/binadox-article-approved-external-load-balancers/
- https://www.binadox.com/blog/binadox-article-restrict-load-balancer-creation-based-on-type/
