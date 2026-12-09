---
title: 'vpc-flow-disabled: VPC Flow Log - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: VPC Flow Log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/vpc/vpc-flow-disabled.yaml
biupoc_url: https://poc.biu.life/ti/lYLmyAEgbt_GAKeDc2CaTP9b_7jBnoALkP5Ap1BFCx7mzq8LjsEQgS3R3D47PEWIX0ZKGWqeYqniFYc
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://orca.security/resources/blog/disabled-vpc-flow-logs/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/vpc_flowlogs_disabled/
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-flow-logs-enabled.html
- https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/Google%20Cloud%20Platform%20Audit%20Logs/Analytic%20Rules/GCPVpcFlowLogsDisabled.yaml
- https://support.huaweicloud.com/intl/en-us/usermanual-vpc/FlowLog_0006.html
- https://orca.security/resources/blog/vpc-with-disabled-flow-logs/
---

# vpc-flow-disabled: VPC Flow Log - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lYLmyAEgbt_GAKeDc2CaTP9b_7jBnoALkP5Ap1BFCx7mzq8LjsEQgS3R3D47PEWIX0ZKGWqeYqniFYc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：VPC Flow Log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The VPC Flow Log is disabled, meaning network traffic data is not being captured or monitored. This lack of logging reduces visibility into network activities, making it difficult to detect and investigate potential security incidents or performance issues.

## PoC

```yaml
id: vpc-flow-disabled

info:
  name: VPC Flow Log - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    The VPC Flow Log is disabled, meaning network traffic data is not being captured or monitored. This lack of logging reduces visibility into network activities, making it difficult to detect and investigate potential security incidents or performance issues.
  reference:
    - https://www.alibabacloud.com/help/en/vpc/user-guide/create-and-manage-flow-log
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-VPC/enable-flow-logs.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-vpc

variables:
  region: "cn-hangzhou"

self-contained: true

flow: |
  code(1)
  for(let VpcId of iterate(template.vpcid)){
    set("vpc", VpcId)
    code(2)
  }

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun vpc DescribeVpcs --region $region

    extractors:
      - type: json
        name: vpcid
        internal: true
        json:
          - '.Vpcs.Vpc[].VpcId'

  - engine:
      - sh
      - bash

    source: |
      aliyun vpc DescribeFlowLogs --RegionId $region --VpcId $vpcid

    matchers:
      - type: word
        words:
          - '"FlowLog": []'

    extractors:
      - type: dsl
        dsl:
          - 'vpcid + " VPC Flow Log is Disabled "'
# digest: 490a004630440220721651a199ad66d9248c520014a542df1de8ee0e95aa8b20688be059ffc1b07902204763733958bc565151af0a403d7ca951193862779fdaa488e62726dca8ed2151:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vpc-flow-disabled-vpc-flow-log-disabled.yaml`](../../pocs/2025/2025_vpc-flow-disabled-vpc-flow-log-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/vpc/vpc-flow-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
- https://orca.security/resources/blog/disabled-vpc-flow-logs/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/vpc_flowlogs_disabled/
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-flow-logs-enabled.html
- https://github.com/Azure/Azure-Sentinel/blob/master/Solutions/Google%20Cloud%20Platform%20Audit%20Logs/Analytic%20Rules/GCPVpcFlowLogsDisabled.yaml
- https://support.huaweicloud.com/intl/en-us/usermanual-vpc/FlowLog_0006.html
- https://orca.security/resources/blog/vpc-with-disabled-flow-logs/
