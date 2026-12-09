---
title: 'gcloud-func-no-vpc-access: No Serverless VPC Access in Google Cloud Functions'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Google Cloud Functions
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-no-vpc-access.yaml
biupoc_url: https://poc.biu.life/ti/rGzrPSWINIGtUTrpYYmi-73D9zODVQjmfgLjkQcfi8cZY8rUowc0ZiNB8BlW9mP57N5et3pzoDBQ-klbklg1g3Do9-qOZxJNynk9snH2rCJNwQjshia5rXPnoaZa
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-no-vpc-access.yaml
- https://docs.cloud.google.com/vpc/docs/configure-serverless-vpc-access
- https://stackoverflow.com/questions/63174983/cloud-functions-refuse-to-access-my-serverless-vpc-connector-in-my-shared-vpc-w
- https://cloud.google.com/blog/products/serverless/connect-to-your-vpc-and-managed-redis-from-app-engine-and-cloud-functions
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-vpc-connector-access-for-cloud-functions-to-reach-private-resources/view
- https://medium.com/@gcpmayanktripathi/bridging-the-gap-how-i-used-serverless-vpc-access-to-connect-cloud-run-with-on-prem-sql-server-0768cc39f1e8
- https://www.pythian.com/blog/secure-the-connection-to-your-vpc-network-from-serverless-environments-in-google-cloud
- https://docs.cloud.google.com/vpc/docs/serverless-vpc-access
- https://cloud.google.com/blog/products/serverless/learn-how-to-use-advanced-vpc-functionality-with-your-cloud-functions
---

# gcloud-func-no-vpc-access: No Serverless VPC Access in Google Cloud Functions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rGzrPSWINIGtUTrpYYmi-73D9zODVQjmfgLjkQcfi8cZY8rUowc0ZiNB8BlW9mP57N5et3pzoDBQ-klbklg1g3Do9-qOZxJNynk9snH2rCJNwQjshia5rXPnoaZa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Google Cloud Functions
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud functions are configured to use Serverless VPC Access in order to connect functions directly to your VPC network, allowing access to other VPC resources such as VM instances, MemoryStore instances, or any other cloud resources with an internal IP address. Without Serverless VPC Access, these functions may not be able to communicate efficiently with other resources in the same VPC.

## PoC

```yaml
id: gcloud-func-no-vpc-access

info:
  name: No Serverless VPC Access in Google Cloud Functions
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud functions are configured to use Serverless VPC Access in order to connect functions directly to your VPC network, allowing access to other VPC resources such as VM instances, MemoryStore instances, or any other cloud resources with an internal IP address. Without Serverless VPC Access, these functions may not be able to communicate efficiently with other resources in the same VPC.
  impact: |
    Lack of Serverless VPC Access in Google Cloud functions can lead to inefficient or failed communications between your serverless functions and other resources within the same VPC, impacting application performance and increasing latency.
  remediation: |
    Configure Serverless VPC Access for your Google Cloud functions by setting the vpcConnector parameter to the name of an already configured VPC connector in your project settings.
  reference:
    - https://cloud.google.com/functions/docs/connecting-vpc
  tags: cloud,devops,gcp,gcloud,google-cloud-functions,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let functionName of iterate(template.functions)){
      set("functionName", functionName)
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
      gcloud functions describe $functionName --region=us-central1 --format="json(vpcConnector)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"No Serverless VPC Access in function: " + functionName + " in " + projectId + " project"'
# digest: 4a0a004730450220397c7cc5e8bbd815dc87d42001c3d67f3ad2a5472ae673d8a30ae79533a5298d0221009dc8716a28b3dbf002ecacb0ea76d8df3890c5fa966d55041b173ea247e57cd4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-func-no-vpc-access-no-serverless-vpc-access-in-google-cloud-functions.yaml`](../../pocs/2025/2025_gcloud-func-no-vpc-access-no-serverless-vpc-access-in-google-cloud-functions.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/function/gcloud-func-no-vpc-access.yaml
- https://docs.cloud.google.com/vpc/docs/configure-serverless-vpc-access
- https://stackoverflow.com/questions/63174983/cloud-functions-refuse-to-access-my-serverless-vpc-connector-in-my-shared-vpc-w
- https://cloud.google.com/blog/products/serverless/connect-to-your-vpc-and-managed-redis-from-app-engine-and-cloud-functions
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-vpc-connector-access-for-cloud-functions-to-reach-private-resources/view
- https://medium.com/@gcpmayanktripathi/bridging-the-gap-how-i-used-serverless-vpc-access-to-connect-cloud-run-with-on-prem-sql-server-0768cc39f1e8
- https://www.pythian.com/blog/secure-the-connection-to-your-vpc-network-from-serverless-environments-in-google-cloud
- https://docs.cloud.google.com/vpc/docs/serverless-vpc-access
- https://cloud.google.com/blog/products/serverless/learn-how-to-use-advanced-vpc-functionality-with-your-cloud-functions
