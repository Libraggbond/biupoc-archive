---
title: 'gcloud-https-lb-logging-disabled: Logging Disabled on HTTP(S) Load Balancers'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud https lb
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-https-lb-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/3K445zwrcMvPifjajZ1cZTZ2eamOVCRqfNGb-tJvcIO50_TpdVvRZ9JmNlVeyZ9LUVPNWjY_FxDCdSMeIZY5D-kKdcVHlTjmQwEWW0G4JUu4MKZDUnbbNxg
references:
- https://docs.cloud.google.com/load-balancing/docs/https/https-logging-monitoring
- https://stackoverflow.com/questions/76954524/disable-logging-on-load-balancer-on-google-cloud
- https://cloud-kb.sentinelone.com/load-balancing-backend-service-logging-disabled
- https://support.icompaas.com/support/solutions/articles/62000233004-2-16-ensure-logging-is-enabled-for-http-s-load-balancer-automated-
- https://docs.cloud.google.com/load-balancing/docs/https/troubleshooting-ext-https-lbs
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# gcloud-https-lb-logging-disabled: Logging Disabled on HTTP(S) Load Balancers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3K445zwrcMvPifjajZ1cZTZ2eamOVCRqfNGb-tJvcIO50_TpdVvRZ9JmNlVeyZ9LUVPNWjY_FxDCdSMeIZY5D-kKdcVHlTjmQwEWW0G4JUu4MKZDUnbbNxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud https lb
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud HTTP(S) load balancers are configured to log all network traffic. Enabling logging on HTTP(S) load balancers is crucial for diagnosing issues and ensuring transparency in traffic management.

## PoC

```yaml
id: gcloud-https-lb-logging-disabled

info:
  name: Logging Disabled on HTTP(S) Load Balancers
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud HTTP(S) load balancers are configured to log all network traffic. Enabling logging on HTTP(S) load balancers is crucial for diagnosing issues and ensuring transparency in traffic management.
  impact: |
    Not having logging enabled on HTTP(S) load balancers can obscure the visibility into traffic patterns and potential security threats, making it difficult to perform accurate diagnostics and incident response.
  remediation: |
    Enable logging on all Google Cloud HTTP(S) load balancers by configuring the logConfig.enable setting to true in the backend services settings.
  reference:
    - https://cloud.google.com/load-balancing/docs/https
  tags: cloud,devops,gcp,gcloud,google-cloud-load-balancing,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMapName of iterate(template.urlMaps)){
      set("urlMapName", urlMapName)
      code(3)
      for(let backendServiceName of iterate(template.backendServices)){
        set("backendServiceName", backendServiceName)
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
      gcloud compute url-maps describe $urlMapName --project $projectId --format="json(defaultService)"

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
      gcloud compute backend-services describe $backendServiceName --project $projectId --format="json(logConfig.enable)"

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"Logging is disabled on load balancer " + urlMapName + " on backend service " + backendServiceName + " in project " + projectId'
# digest: 490a0046304402201ecd1421a73c7a728574863b437ad515bff8ac5d2d5b935556daa8249f0a2b92022053bc1337276338c17d007ae66fad43f32c0d9ad2f970322a1ba0bc96676555ee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-https-lb-logging-disabled-logging-disabled-on-http-s-load-balancers.yaml`](../../pocs/2025/2025_gcloud-https-lb-logging-disabled-logging-disabled-on-http-s-load-balancers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/loadbalancing/gcloud-https-lb-logging-disabled.yaml
- https://docs.cloud.google.com/load-balancing/docs/https/https-logging-monitoring
- https://stackoverflow.com/questions/76954524/disable-logging-on-load-balancer-on-google-cloud
- https://cloud-kb.sentinelone.com/load-balancing-backend-service-logging-disabled
- https://support.icompaas.com/support/solutions/articles/62000233004-2-16-ensure-logging-is-enabled-for-http-s-load-balancer-automated-
- https://docs.cloud.google.com/load-balancing/docs/https/troubleshooting-ext-https-lbs
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
