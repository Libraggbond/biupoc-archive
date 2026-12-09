---
title: 'stack-termination-disabled: CloudFormation Termination Protection - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFormation
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-termination-disabled.yaml
biupoc_url: https://poc.biu.life/ti/Te5e97HmzDHauvG-18tmcWNm7Tp00wdg5CK49P5j2ZWwPV-6JJaGgmeYrwQXohEHROGxc2p9yA1B2mh0TMwsW5z00B59BjTYamM9j0vNWz8
references:
- https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html
- https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-termination-protection.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/eksctl-io/eksctl/issues/8663
- https://support.icompaas.com/support/solutions/articles/62000233695-ensure-termination-protection-for-cloudformation-stacks-enabled
- https://aws.amazon.com/blogs/mt/use-aws-cloudformation-stack-termination-protection-and-rollback-triggers-to-maintain-infrastructure-availability/
- https://stackoverflow.com/questions/57615353/ansible-delete-stack-with-termination-protection
- https://www.serverless.com/plugins/serverless-stack-termination-protection
- https://github.com/aws/aws-cdk/issues/1682
- https://hub.prowler.com/check/cloudformation_stacks_termination_protection_enabled
---

# stack-termination-disabled: CloudFormation Termination Protection - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Te5e97HmzDHauvG-18tmcWNm7Tp00wdg5CK49P5j2ZWwPV-6JJaGgmeYrwQXohEHROGxc2p9yA1B2mh0TMwsW5z00B59BjTYamM9j0vNWz8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFormation
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Termination Protection safety feature is enabled for your Amazon CloudFormation stacks in order to protect them from being accidentally deleted.

## PoC

```yaml
id: stack-termination-disabled

info:
  name: CloudFormation Termination Protection - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that Termination Protection safety feature is enabled for your Amazon CloudFormation stacks in order to protect them from being accidentally deleted.
  impact: |
    Disabled termination protection increases the risk of accidental deletion of critical CloudFormation stacks.
  remediation: |
    Enable termination protection for critical CloudFormation stacks by setting TerminationProtection to true in the stack settings, preventing accidental deletions.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFormation/stack-termination-protection.html
    - http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html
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
      aws cloudformation list-stacks --region $region --stack-status-filter CREATE_COMPLETE --output json --query 'StackSummaries[*].StackName'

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
        aws cloudformation describe-stacks --region $region --stack-name $stacksummary --query 'Stacks[*].EnableTerminationProtection' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"CloudFormation Termination Protection " + stacksummary + " is Disabled"'
# digest: 4b0a004830460221008a2e3415182e202a607c9e30aa6cbac326038dd23f1209a7c133a713cc21b2730221009f32c2fb6c20a62e81094b8fbe1ad127c36237c9c6c813edf579d3c7ddc2983c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stack-termination-disabled-cloudformation-termination-protection-disabled.yaml`](../../pocs/2025/2025_stack-termination-disabled-cloudformation-termination-protection-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudformation/stack-termination-disabled.yaml
- https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html
- https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-termination-protection.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/eksctl-io/eksctl/issues/8663
- https://support.icompaas.com/support/solutions/articles/62000233695-ensure-termination-protection-for-cloudformation-stacks-enabled
- https://aws.amazon.com/blogs/mt/use-aws-cloudformation-stack-termination-protection-and-rollback-triggers-to-maintain-infrastructure-availability/
- https://stackoverflow.com/questions/57615353/ansible-delete-stack-with-termination-protection
- https://www.serverless.com/plugins/serverless-stack-termination-protection
- https://github.com/aws/aws-cdk/issues/1682
- https://hub.prowler.com/check/cloudformation_stacks_termination_protection_enabled
