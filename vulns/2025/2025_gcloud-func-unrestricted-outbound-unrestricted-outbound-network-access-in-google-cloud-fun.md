---
title: 'gcloud-func-unrestricted-outbound: Unrestricted Outbound Network Access in Google Cloud Functions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-func-unrestricted-outbound
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-unrestricted-outbound.yaml
biupoc_url: https://poc.biu.life/ti/WTL0wkZdSkJ975SWmsWMeZzLrVPtERsTjineM51yIc35BWJYj5mXsTS1d3E6aKiHDIAh4cPuFeglAIJOUq2cfX5Pha84GjUxuHqrrC8MI0z-ovkuVPmjzJ3F4U68SfvUZut7BZpjpg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudRun/unrestricted-outbound-network-access.html
- https://cloud.google.com/blog/topics/developers-practitioners/avoiding-gcf-anti-patterns-part-3-how-establish-outbound-connections-correctly
- https://docs.cloud.google.com/run/docs/configuring/static-outbound-ip
- https://paladincloud.io/gcp-security-best-practices/google-cloud-functions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/unrestricted-outbound-network-access.html
- https://docs.cloud.google.com/functions/quotas
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-egress-firewall-rules-to-restrict-outbound-traffic-in-gcp-vpc/view
---

# gcloud-func-unrestricted-outbound: Unrestricted Outbound Network Access in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WTL0wkZdSkJ975SWmsWMeZzLrVPtERsTjineM51yIc35BWJYj5mXsTS1d3E6aKiHDIAh4cPuFeglAIJOUq2cfX5Pha84GjUxuHqrrC8MI0z-ovkuVPmjzJ3F4U68SfvUZut7BZpjpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-func-unrestricted-outbound
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud functions are not configured to allow unrestricted outbound network access in order to prevent security vulnerabilities and minimize cloud costs. To ensure that your function's outbound traffic is restricted to internal IP ranges and can't communicate with external networks or the public Internet, set the VpcConnectorEgressSettings parameter to PRIVATE_RANGES_ONLY.

## PoC

```yaml
id: gcloud-func-unrestricted-outbound

info:
  name: Unrestricted Outbound Network Access in Google Cloud Functions
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud functions are not configured to allow unrestricted outbound network access in order to prevent security vulnerabilities and minimize cloud costs. To ensure that your function's outbound traffic is restricted to internal IP ranges and can't communicate with external networks or the public Internet, set the VpcConnectorEgressSettings parameter to PRIVATE_RANGES_ONLY.
  impact: |
    Allowing unrestricted outbound network access can lead to potential security risks such as data exfiltration and increased cloud costs from unexpected external network communications.
  remediation: |
    Configure the VpcConnectorEgressSettings of your Google Cloud functions to PRIVATE_RANGES_ONLY to ensure all outgoing traffic is limited to internal IP ranges only.
  reference:
    - https://cloud.google.com/functions/docs/networking/network-settings
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionDetail of iterate(template.functions)){
      set("functionName", functionDetail)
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
      gcloud functions list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: functions
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud functions describe $functionName --format="json(serviceConfig.vpcConnectorEgressSettings)"

    matchers:
      - type: word
        words:
          - 'null'
          - 'ALL_TRAFFIC'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Unrestricted Outbound Network Access in function: " + functionName + ", Region: " + functionRegion + ", Project: " + projectId'
# digest: 4b0a00483046022100a75b77f6381dd1f3ca9111e082c1350f036c6632e7d5f8ca4ae70a2ff607073b022100eaa16389e41d43946e1f6a7aa2c230084341a13c49f03ca90a57eab049b3b02f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-unrestricted-outbound-unrestricted-outbound-network-access-in-google-cloud-fun.yaml`](../../pocs/2025/2025_gcloud-func-unrestricted-outbound-unrestricted-outbound-network-access-in-google-cloud-fun.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-unrestricted-outbound.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudRun/unrestricted-outbound-network-access.html
- https://cloud.google.com/blog/topics/developers-practitioners/avoiding-gcf-anti-patterns-part-3-how-establish-outbound-connections-correctly
- https://docs.cloud.google.com/run/docs/configuring/static-outbound-ip
- https://paladincloud.io/gcp-security-best-practices/google-cloud-functions/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudFunction/unrestricted-outbound-network-access.html
- https://docs.cloud.google.com/functions/quotas
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-egress-firewall-rules-to-restrict-outbound-traffic-in-gcp-vpc/view
