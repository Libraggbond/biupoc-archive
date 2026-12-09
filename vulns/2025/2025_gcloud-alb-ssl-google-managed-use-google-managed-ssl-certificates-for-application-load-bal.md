---
title: 'gcloud-alb-ssl-google-managed: Use Google-Managed SSL Certificates for Application Load Balancers'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-alb-ssl-google-managed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-alb-ssl-google-managed.yaml
biupoc_url: https://poc.biu.life/ti/Qlur2l3AOoD_DhOvNjHwphoLrRtyoppGPo2J0g769X2-RqQr5RrVw6dr105A_oFyTX9Tbbg8BNIumQNzLGeJtEc_xvnYPFFhE9nIMBgsbip_FH01RBulHKcZx_Y6x52Azqk_8890vUYC
references:
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLoadBalancing/use-google-managed-certificates.html
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates
- https://serverfault.com/questions/1162059/google-cloud-load-balancing-cannot-select-google-managed-ssl-certificate
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-certificate-manager-to-manage-ssl-certificates-for-gcp-load-balancers/view
- https://cloud.google.com/blog/products/networking/deep-dive-into-managed-tls-certs-for-https-load-balancers
- https://www.binadox.com/blog/binadox-article-use-google-managed-certificates/
- https://dev.to/latchudevops/part-69-global-external-load-balancer-with-https-google-managed-ssl-in-gcp-cloud-21gd
- https://docs.cloud.google.com/certificate-manager/docs/deploy-google-managed-lb-auth
- https://xebia.com/blog/deploy-a-https-load-balancer-with-wildcard-ssl-certificate-on-google-cloud-platform/
---

# gcloud-alb-ssl-google-managed: Use Google-Managed SSL Certificates for Application Load Balancers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qlur2l3AOoD_DhOvNjHwphoLrRtyoppGPo2J0g769X2-RqQr5RrVw6dr105A_oFyTX9Tbbg8BNIumQNzLGeJtEc_xvnYPFFhE9nIMBgsbip_FH01RBulHKcZx_Y6x52Azqk_8890vUYC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-alb-ssl-google-managed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your external Application Load Balancers (ALBs) are configured to use Google-managed SSL certificates instead of self-signed certificates in order to avoid triggering browser warnings and adding distrust for users visiting your site.

## PoC

```yaml
id: gcloud-alb-ssl-google-managed

info:
  name: Use Google-Managed SSL Certificates for Application Load Balancers
  author: princechaddha
  severity: high
  description: |
    Ensure that your external Application Load Balancers (ALBs) are configured to use Google-managed SSL certificates instead of self-signed certificates in order to avoid triggering browser warnings and adding distrust for users visiting your site.
  impact: |
    Using self-signed certificates can lead to browser warnings, which can deter users from visiting your site and reduce the trustworthiness of your service.
  remediation: |
    Configure your Application Load Balancers to use Google-managed SSL certificates to ensure trust and proper security standards.
  reference:
    - https://cloud.google.com/load-balancing/docs/ssl-certificates
  tags: cloud,devops,gcp,gcloud,google-cloud-load-balancing,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMap of iterate(template.urlMaps)){
      set("urlMap", urlMap)
      code(3)
      let filteredProxies = template.targetProxies.filter(proxy => proxy.urlMap === urlMap)
      for(let proxy of filteredProxies){
        proxy = JSON.parse(proxy)
        set("targetProxy", proxy.name)
        set("sslCertificate", proxy.sslCertificates[0])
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
      gcloud compute target-https-proxies list --project $projectId --global --format="json(name,urlMap,sslCertificates)"

    extractors:
      - type: json
        name: targetProxies
        internal: true
        json:
          - '.[] | {name, urlMap, sslCertificates}'

  - engine:
      - sh
      - bash
    source: |
      gcloud certificate-manager certificates describe $sslCertificate --project $projectId

    matchers:
      - type: word
        part: body
        words:
          - "NOT_FOUND"

    extractors:
      - type: dsl
        dsl:
          - '"ALB with non-managed SSL certificate: " + urlMap + ", Proxy: " + targetProxy + ", Certificate: " + sslCertificate + ", Project: " + projectId'
# digest: 4a0a00473045022100b000190f81d165b6c0ba309df754bcbb803568f9df4294ef2e5f51d0c937526a02206400863524faadecabf8d69c7506a989fc394faa931dbf3d46111bbb30b6f251:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-alb-ssl-google-managed-use-google-managed-ssl-certificates-for-application-load-bal.yaml`](../../pocs/2025/2025_gcloud-alb-ssl-google-managed-use-google-managed-ssl-certificates-for-application-load-bal.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-alb-ssl-google-managed.yaml
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLoadBalancing/use-google-managed-certificates.html
- https://docs.cloud.google.com/load-balancing/docs/ssl-certificates
- https://serverfault.com/questions/1162059/google-cloud-load-balancing-cannot-select-google-managed-ssl-certificate
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-certificate-manager-to-manage-ssl-certificates-for-gcp-load-balancers/view
- https://cloud.google.com/blog/products/networking/deep-dive-into-managed-tls-certs-for-https-load-balancers
- https://www.binadox.com/blog/binadox-article-use-google-managed-certificates/
- https://dev.to/latchudevops/part-69-global-external-load-balancer-with-https-google-managed-ssl-in-gcp-cloud-21gd
- https://docs.cloud.google.com/certificate-manager/docs/deploy-google-managed-lb-auth
- https://xebia.com/blog/deploy-a-https-load-balancer-with-wildcard-ssl-certificate-on-google-cloud-platform/
