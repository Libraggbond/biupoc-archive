---
title: 'gcloud-nat-static-ip-unconfigured: Cloud NAT Gateways Not Configured with Reserved Static IPs'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-static-ip-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/zuiVRz3IUiRHpVkE7Ubh4m8H4Em64VFyqQ3YUetXRHUwrto6z6vXXIj-GLD_sq9-a2POEY3erVvsXlOjxlJhrFrr42Z1HhERYzxqLGf8u4YXA5ms82mTmzv8lx5EDqbZayFTypZMbXk
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/NetworkConnectivity/use-reserved-external-ips.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-static-ip-addresses-for-cloud-nat-in-gcp-for-third-party-api-allowlisting/view
- https://docs.cloud.google.com/run/docs/configuring/static-outbound-ip
- https://www.binadox.com/blog/binadox-article-use-reserved-external-ips/
- https://cve.imfht.com/poc_detail/b4ce7db85c7972fecec5a6c2d2a2f5162b0d668f?lang=en
- https://cloud.google.com/blog/products/networking/6-best-practices-for-running-cloud-nat
- https://dev.to/lbcristaldo/static-ip-addresses-for-gke-outbound-traffic-a-practical-guide-to-cloud-nat-1ie8
- https://stackoverflow.com/questions/56773692/terraform-google-cloud-nat-using-reserved-static-ip
---

# gcloud-nat-static-ip-unconfigured: Cloud NAT Gateways Not Configured with Reserved Static IPs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zuiVRz3IUiRHpVkE7Ubh4m8H4Em64VFyqQ3YUetXRHUwrto6z6vXXIj-GLD_sq9-a2POEY3erVvsXlOjxlJhrFrr42Z1HhERYzxqLGf8u4YXA5ms82mTmzv8lx5EDqbZayFTypZMbXk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud NAT gateways are configured to use static reserved external IPs in order to maintain consistent outbound IP addresses, which are critical for services requiring IP allowlisting, auditing, or compliance.

## PoC

```yaml
id: gcloud-nat-static-ip-unconfigured

info:
  name: Cloud NAT Gateways Not Configured with Reserved Static IPs
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud NAT gateways are configured to use static reserved external IPs in order to maintain consistent outbound IP addresses, which are critical for services requiring IP allowlisting, auditing, or compliance.
  impact: |
    Without static reserved external IPs, Cloud NAT gateways may use ephemeral IPs, causing disruptions in services requiring IP-based restrictions and compliance requirements.
  remediation: |
    Configure your Google Cloud NAT gateways to use static reserved external IPs by reserving external IPs and attaching them to the NAT configuration.
  reference:
    - https://cloud.google.com/nat/docs/using-nat
  tags: cloud,devops,gcp,gcloud,google-cloud-nat,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let networkName of iterate(template.networks)){
      set("networkName", networkName)
      code(3)
      for(let routerName of iterate(template.routers)){
        set("routerName", routerName)
        code(4)
        for(let natName of iterate(template.nats)){
          set("natName", natName)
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
      gcloud compute networks list --project=$projectId --format="json(name)"

    extractors:
      - type: json
        name: networks
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers list --project=$projectId --filter="network:($networkName)" --format="json(name)"

    extractors:
      - type: json
        name: routers
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers nats list --region=$region --router=$routerName --format="json(name)"

    extractors:
      - type: json
        name: nats
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers nats describe $natName --region=$region --router=$routerName --format="json(natIps)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Cloud NAT gateway " + natName + " under Router " + routerName + " in Network " + networkName + " of Project " + projectId + " does not have static reserved external IPs configured."'
# digest: 4b0a00483046022100f41365261aab789ee88e6f48ba6bf7ebd4f92da106705128429995fd19ab0a77022100fa4ef52aa7c3bd6e86d42a6fba8d22f6aef2fd60338203d22b9224e3e7ff8fe2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-nat-static-ip-unconfigured-cloud-nat-gateways-not-configured-with-reserved-static-i.yaml`](../../pocs/2025/2025_gcloud-nat-static-ip-unconfigured-cloud-nat-gateways-not-configured-with-reserved-static-i.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-static-ip-unconfigured.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/NetworkConnectivity/use-reserved-external-ips.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-static-ip-addresses-for-cloud-nat-in-gcp-for-third-party-api-allowlisting/view
- https://docs.cloud.google.com/run/docs/configuring/static-outbound-ip
- https://www.binadox.com/blog/binadox-article-use-reserved-external-ips/
- https://cve.imfht.com/poc_detail/b4ce7db85c7972fecec5a6c2d2a2f5162b0d668f?lang=en
- https://cloud.google.com/blog/products/networking/6-best-practices-for-running-cloud-nat
- https://dev.to/lbcristaldo/static-ip-addresses-for-gke-outbound-traffic-a-practical-guide-to-cloud-nat-1ie8
- https://stackoverflow.com/questions/56773692/terraform-google-cloud-nat-using-reserved-static-ip
