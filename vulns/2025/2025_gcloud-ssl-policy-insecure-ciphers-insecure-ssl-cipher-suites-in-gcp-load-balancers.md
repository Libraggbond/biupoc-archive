---
title: 'gcloud-ssl-policy-insecure-ciphers: Insecure SSL Cipher Suites in GCP Load Balancers'
cve: ''
severity: 中危
type: ''
vendor: ''
product: GCP Load Balancers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-ssl-policy-insecure-ciphers.yaml
biupoc_url: https://poc.biu.life/ti/G9ALYNqU5klZMmHv06wUnB7BHd0CDEOYbAtwKpGHoz8QV2BHG-lB0jctFEpuekeLpU0RvwCeS__Y6tkzhlYfkjLO5fpPq3ootieawCNABTyQIeX3PJpZATh_Ioup6h-wrDs
references:
- https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts
- https://www.binadox.com/blog/binadox-article-weak-cipher-suites-checks/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:9fe279662d30ed47cf0bd8aae4cec661
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-3
- https://cloud.google.com/blog/products/gcp/announcing-ssl-policies-for-https-and-ssl-proxy-load-balancers
- https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies
- https://www.geeksforgeeks.org/cloud-computing/google-cloud-ssl-policies/
- https://fabianlee.org/2022/03/07/gcp-enabling-ssl-policies-on-https-lb-ingress/
---

# gcloud-ssl-policy-insecure-ciphers: Insecure SSL Cipher Suites in GCP Load Balancers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G9ALYNqU5klZMmHv06wUnB7BHd0CDEOYbAtwKpGHoz8QV2BHG-lB0jctFEpuekeLpU0RvwCeS__Y6tkzhlYfkjLO5fpPq3ootieawCNABTyQIeX3PJpZATh_Ioup6h-wrDs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：GCP Load Balancers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This check scans SSL policies of Google Cloud HTTPS and SSL Proxy load balancers to identify insecure cipher suites. It ensures SSL policies use TLS 1.2 with secure profiles and exclude weak ciphers.

## PoC

```yaml
id: gcloud-ssl-policy-insecure-ciphers

info:
  name: Insecure SSL Cipher Suites in GCP Load Balancers
  author: princechaddha
  severity: medium
  description: |
    This check scans SSL policies of Google Cloud HTTPS and SSL Proxy load balancers to identify insecure cipher suites. It ensures SSL policies use TLS 1.2 with secure profiles and exclude weak ciphers.
  impact: |
    Insecure cipher suites can lead to vulnerabilities, allowing attackers to decrypt or intercept data.
  remediation: |
    Ensure SSL policies use MODERN or RESTRICTED profiles, or a secure CUSTOM profile without weak ciphers.
  reference:
    - https://cloud.google.com/load-balancing/docs/ssl-policies
  tags: cloud,devops,gcp,gcloud,google-cloud-load-balancing,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let proxy of iterate(template.httpsProxies)){
      set("sslPolicy", proxy.sslPolicy)
      code(4)
    }
    code(3)
    for(let proxy of iterate(template.sslProxies)){
      set("sslPolicy", proxy.sslPolicy)
      code(4)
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
        internal: true
        name: projectIds
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute target-https-proxies list --project $projectId --format="json(name,sslPolicy)"

    extractors:
      - type: json
        internal: true
        name: httpsProxies
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute target-ssl-proxies list --project $projectId --format="json(name,sslPolicy)"

    extractors:
      - type: json
        internal: true
        name: sslProxies
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute ssl-policies describe $sslPolicy --format="json(minTlsVersion,profile,enabledFeatures)"

    matchers:
      - type: word
        words:
          - 'TLS_1_0'
          - 'TLS_RSA_WITH_AES_128_GCM_SHA256'
          - 'TLS_RSA_WITH_AES_256_GCM_SHA384'
          - 'TLS_RSA_WITH_AES_128_CBC_SHA'
          - 'TLS_RSA_WITH_AES_256_CBC_SHA'
          - 'TLS_RSA_WITH_3DES_EDE_CBC_SHA'

      - type: dsl
        dsl:
          - '"Insecure SSL Policy Detected in Proxy: " + sslPolicy + " in Project: " + projectId'
# digest: 490a0046304402207fa271060d3c05012c584090bfc5fc7146cb541b9dd51961b9b67ca96e694a58022030c8337c0aa6c949067dd0a59183b425f8514bf25264388c37cf6a7be26dc649:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-ssl-policy-insecure-ciphers-insecure-ssl-cipher-suites-in-gcp-load-balancers.yaml`](../../pocs/2025/2025_gcloud-ssl-policy-insecure-ciphers-insecure-ssl-cipher-suites-in-gcp-load-balancers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-ssl-policy-insecure-ciphers.yaml
- https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts
- https://www.binadox.com/blog/binadox-article-weak-cipher-suites-checks/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:9fe279662d30ed47cf0bd8aae4cec661
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/bc-gcp-networking-3
- https://cloud.google.com/blog/products/gcp/announcing-ssl-policies-for-https-and-ssl-proxy-load-balancers
- https://docs.cloud.google.com/load-balancing/docs/use-ssl-policies
- https://www.geeksforgeeks.org/cloud-computing/google-cloud-ssl-policies/
- https://fabianlee.org/2022/03/07/gcp-enabling-ssl-policies-on-https-lb-ingress/
