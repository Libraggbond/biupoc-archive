---
title: 'gcloud-nat-logging-disabled: Logging Disabled for Cloud NAT Gateways'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/McV6qx3Xu8stw2ucb23bLluu6B8ZhSJjTSGFo8ja_Y5LmHyioCt05AZY7PktT-5KLqJr2ZyoXvqfXvZWlPFVIQXI4ywp2a1P4fisHCj2hbM
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/NetworkConnectivity/enable-logging.html
- https://docs.cloud.google.com/nat/docs/monitoring
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-analyze-cloud-nat-logging-for-troubleshooting-in-gcp/view
- https://docs.cloud.google.com/nat/docs/troubleshooting
- https://cloud.google.com/blog/products/networking/6-best-practices-for-running-cloud-nat
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-nat-logging-disabled: Logging Disabled for Cloud NAT Gateways

> 数据来源：[BiuPoC](https://poc.biu.life/ti/McV6qx3Xu8stw2ucb23bLluu6B8ZhSJjTSGFo8ja_Y5LmHyioCt05AZY7PktT-5KLqJr2ZyoXvqfXvZWlPFVIQXI4ywp2a1P4fisHCj2hbM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that logging is enabled for your Google Cloud NAT gateways in order to log NAT connections and errors for audit and troubleshooting purposes. When logging is enabled, a log entry is generated in two scenarios: when a network connection using NAT is successfully created and when a packet is dropped due to the unavailability of NAT ports.

## PoC

```yaml
id: gcloud-nat-logging-disabled

info:
  name: Logging Disabled for Cloud NAT Gateways
  author: princechaddha
  severity: medium
  description: |
    Ensure that logging is enabled for your Google Cloud NAT gateways in order to log NAT connections and errors for audit and troubleshooting purposes. When logging is enabled, a log entry is generated in two scenarios: when a network connection using NAT is successfully created and when a packet is dropped due to the unavailability of NAT ports.
  impact: |
    If logging is disabled for Cloud NAT gateways, it can lead to the loss of critical audit and troubleshooting information, hindering effective network monitoring and issue resolution.
  remediation: |
    Enable logging for your Google Cloud NAT gateways by setting the `logConfig.enable` parameter to `True`. This ensures that all NAT connection and error activities are logged appropriately.
  reference:
    - https://cloud.google.com/nat/docs/logging
  tags: cloud,devops,gcp,gcloud,google-cloud-nat,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let network of iterate(template.networks)){
      set("network", network)
      code(3)
      for(let router of iterate(template.routers)){
        set("router", router)
        code(4)
        for(let nat of iterate(template.nats)){
          set("nat", nat)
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
      gcloud compute routers list --project=$projectId --filter="network:($network)" --format="json(name,region)"

    extractors:
      - type: json
        name: routers
        internal: true
        json:
          - '.[].name'
          - '.[].region'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute routers nats list --region=$region --router=$router --format="json(name)"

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
      gcloud compute routers nats describe $nat --region=$region --router=$router --format="json(logConfig.enable)"

    matchers:
      - type: word
        words:
          - 'False'

    extractors:
      - type: dsl
        dsl:
          - '"Logging is disabled for Cloud NAT Gateway: " + nat + " in Router: " + router + " of Network: " + network + " in Project: " + projectId'
# digest: 4b0a00483046022100da683e1f5ca62ccdac283d547bbb5c9eaaec1ebdf3f92dd53d6c9cd3e79dfac902210097d39bdc28dc6a74d916035cb4acfa6d2e17d31f99c037dfb2f531708f0784ee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-nat-logging-disabled-logging-disabled-for-cloud-nat-gateways.yaml`](../../pocs/2025/2025_gcloud-nat-logging-disabled-logging-disabled-for-cloud-nat-gateways.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/nat/gcloud-nat-logging-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/NetworkConnectivity/enable-logging.html
- https://docs.cloud.google.com/nat/docs/monitoring
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-analyze-cloud-nat-logging-for-troubleshooting-in-gcp/view
- https://docs.cloud.google.com/nat/docs/troubleshooting
- https://cloud.google.com/blog/products/networking/6-best-practices-for-running-cloud-nat
- https://nuclei-templates.com/vulnerability/dast/
