---
title: 'ack-cluster-api-public: Public Access to ACK Cluster''s API Server - Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ack-cluster-api-public
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-api-public.yaml
biupoc_url: https://poc.biu.life/ti/gxK0-XvircX6ni1QWxUq2p6hYmzm56FnXp06IMqgBif_yFZ1ZOGynQWi8e4uJMCLzou2IR2K0530KCQzvmMhvZYIBBiID2v7ow4FI1RM8o5xjX84DhuwzLj_uA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/alibaba/ack-cluster-api-public.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/control-public-access-to-the-api-server-of-a-cluster
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/configure-network-acls-for-the-api-server-of-an-ack-cluster
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/
---

# ack-cluster-api-public: Public Access to ACK Cluster's API Server - Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gxK0-XvircX6ni1QWxUq2p6hYmzm56FnXp06IMqgBif_yFZ1ZOGynQWi8e4uJMCLzou2IR2K0530KCQzvmMhvZYIBBiID2v7ow4FI1RM8o5xjX84DhuwzLj_uA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ack-cluster-api-public
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your ACK cluster's API server is not publicly accessible in order to avoid exposing private data and minimizing security risks. The level of access to your Kubernetes API server depends on your application use cases, however, for most use cases, the Kubernetes API Server should be accessible only from within your Virtual Private Cloud (VPC).

## PoC

```yaml
id: ack-cluster-api-public

info:
  name: Public Access to ACK Cluster's API Server - Enabled
  author: ritikchaddha
  severity: high
  description: |
    Ensure that your ACK cluster's API server is not publicly accessible in order to avoid exposing private data and minimizing security risks. The level of access to your Kubernetes API server depends on your application use cases, however, for most use cases, the Kubernetes API Server should be accessible only from within your Virtual Private Cloud (VPC).
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/private-cluster.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,ack

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun cs GET /clusters --header "Content-Type=application/json;" --body "{}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'master_url":'
          - 'api_server_endpoint\":\"'

      - type: word
        words:
          - 'api_server_endpoint\":\"\",'
        negative: true
# digest: 4b0a00483046022100b7fc429fd01243451efc9c2af29a4f7dd9fa7d3d472f6b2390b237f52c8d29bd022100e7e94a2b747bfaf80f269494c33d26ad15655c94116df0673fc9002d46206901:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ack-cluster-api-public-public-access-to-ack-cluster-s-api-server-enabled.yaml`](../../pocs/2025/2025_ack-cluster-api-public-public-access-to-ack-cluster-s-api-server-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ack/ack-cluster-api-public.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/alibaba/ack-cluster-api-public.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/control-public-access-to-the-api-server-of-a-cluster
- https://www.alibabacloud.com/help/en/ack/ack-managed-and-ack-dedicated/user-guide/configure-network-acls-for-the-api-server-of-an-ack-cluster
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-ACK/
