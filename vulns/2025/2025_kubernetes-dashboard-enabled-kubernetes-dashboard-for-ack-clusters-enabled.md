---
title: 'kubernetes-dashboard-enabled: Kubernetes Dashboard for ACK Clusters - Enabled'
cve: ''
severity: 中危
type: ''
vendor: kubernetes
product: Kubernetes Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/kubernetes-dashboard-enabled.yaml
biupoc_url: https://poc.biu.life/ti/OlUyKxa5ai_hwle5QeDJ4AnTrEGBiTo60J_1LNo-yHiAaCcXL8eKB1z-bsj0g7Av8D_i3SRcK9w6HnYG67X3xGLlzLWso2lB0PbuwzgXs-bca7I
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/disable-kubernetes-dashboard.html
- https://www.alibabacloud.com/help/en/ack/product-overview/ack-ends-support-for-kubernetes-dashboard
- https://github.com/projectdiscovery/nuclei-templates
---

# kubernetes-dashboard-enabled: Kubernetes Dashboard for ACK Clusters - Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OlUyKxa5ai_hwle5QeDJ4AnTrEGBiTo60J_1LNo-yHiAaCcXL8eKB1z-bsj0g7Av8D_i3SRcK9w6HnYG67X3xGLlzLWso2lB0PbuwzgXs-bca7I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kubernetes Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Kubernetes Dashboard (Dashboard WebUI) is disabled for your ACK clusters in order to enhance cluster security and prevent potential attack vectors. The Kubernetes Dashboard is a web-based user interface (UI) that provides a visual representation and management capabilities for Kubernetes clusters. It allows users to monitor and interact with the resources within the cluster, such as pods, deployments, and services, through a graphical interface rather than using command-line tools.

## PoC

```yaml
id: kubernetes-dashboard-enabled

info:
  name: Kubernetes Dashboard for ACK Clusters - Enabled
  author: ritikchaddha
  severity: medium
  description: |
    Ensure that Kubernetes Dashboard (Dashboard WebUI) is disabled for your ACK clusters in order to enhance cluster security and prevent potential attack vectors. The Kubernetes Dashboard is a web-based user interface (UI) that provides a visual representation and management capabilities for Kubernetes clusters. It allows users to monitor and interact with the resources within the cluster, such as pods, deployments, and services, through a graphical interface rather than using command-line tools.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/disable-kubernetes-dashboard.html
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,ack

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for (let cluster_id of iterate(template.cluster)) {
    set("cluster", cluster_id)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun cs GET /clusters --header "Content-Type=application/json;" --body "{}"

    extractors:
      - type: json
        name: cluster
        internal: true
        json:
          - '.[].cluster_id'

  - engine:
      - sh
      - bash
    source: |
      aliyun cs DescribeClusterAddonsVersion --ClusterId $cluster

    matchers:
      - type: word
        words:
          - 'kubernetes-dashboard'

    extractors:
      - type: dsl
        dsl:
          - 'cluster + " Kubernetes Dashboard is enabled for the selected ACK cluster"'
# digest: 4b0a00483046022100b4f98ba55922b99ffbf57dd68fa814f198dd99130e9d1d6c168a246eb842d3260221009a8c004329b2015cefef39ffbb2c7abda163de2e0d00132796e1cc133d5a5531:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-dashboard-enabled-kubernetes-dashboard-for-ack-clusters-enabled.yaml`](../../pocs/2025/2025_kubernetes-dashboard-enabled-kubernetes-dashboard-for-ack-clusters-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/kubernetes-dashboard-enabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/disable-kubernetes-dashboard.html
- https://www.alibabacloud.com/help/en/ack/product-overview/ack-ends-support-for-kubernetes-dashboard
- https://github.com/projectdiscovery/nuclei-templates
