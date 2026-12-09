---
title: 'stack-policy-not-inuse: CloudFormation Stack Policy - Not In Use'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFormation
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-policy-not-inuse.yaml
biupoc_url: https://poc.biu.life/ti/YPXx7VljxjE6zLYXCe4bXDShC-0YXgJddDShTPFv1xTL6sXoKLfC3n7xEmiPkwegbRsc0HKLkifVl3yOO1pAHPD0CVeNhutOYPNPyW9dXmI-WY0
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloudformation/aws/stack-policy-not-inuse.yaml
---

# stack-policy-not-inuse: CloudFormation Stack Policy - Not In Use

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YPXx7VljxjE6zLYXCe4bXDShC-0YXgJddDShTPFv1xTL6sXoKLfC3n7xEmiPkwegbRsc0HKLkifVl3yOO1pAHPD0CVeNhutOYPNPyW9dXmI-WY0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFormation
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure your AWS CloudFormation stacks are using policies as a fail-safe mechanism in order to prevent accidental updates to stack resources.

## PoC

```yaml
id: stack-policy-not-inuse

info:
  name: CloudFormation Stack Policy - Not In Use
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure your AWS CloudFormation stacks are using policies as a fail-safe mechanism in order to prevent accidental updates to stack resources.
  impact: |
    Lack of a CloudFormation Stack Policy allows unrestricted modifications to stack resources, increasing the risk of unintended or harmful changes.
  remediation: |
    Implement a CloudFormation Stack Policy to restrict updates to critical resources, defining explicit rules for which resources can be modified during stack updates.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFormation/cloudformation-stack-policy.html
    - http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/protect-stack-resources.html
  tags: cloud,devops,aws,amazon,cloudformation,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let StackSummaries of iterate(template.stacksummaries)){
    set("stacksummary", StackSummaries)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudformation list-stacks --region $region --output json --query 'StackSummaries[*].StackName'

    extractors:
      - type: json
        name: stacksummaries
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws cloudformation get-stack-policy --region $region --stack-name $stacksummary --output json

    matchers:
      - type: word
        words:
          - 'StackPolicyBody'
          - 'Effect'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'stacksummary + " No Stack Policy In Use"'
# digest: 4b0a00483046022100a746affd01686c4b233d818424db502ef0dd44c73af71e06408ad6643c49817b022100ec9758a323f48a9ec00e94eb8669ad58551fd8b2cbb8fc0d1ad835020645cd13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stack-policy-not-inuse-cloudformation-stack-policy-not-in-use.yaml`](../../pocs/2025/2025_stack-policy-not-inuse-cloudformation-stack-policy-not-in-use.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-policy-not-inuse.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloudformation/aws/stack-policy-not-inuse.yaml
