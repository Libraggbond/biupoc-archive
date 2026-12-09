---
title: 'cloudtrail-log-integrity: CloudTrail Log Integrity Validation not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cloudtrail-log-integrity
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-log-integrity.yaml
biupoc_url: https://poc.biu.life/ti/bxHOkfHZAL3PPV5iNaay6IG5FEIO_QK5zTL7E2s6_LB8xb1j6WCZhLHxq2uMsE59agkKIjlNGu8B42Vbex7HXjijKu8Khnv0snMZ8KvoaQ-JSroBJ2w
references:
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-enabling.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html
- https://help.drata.com/en/articles/10029049-test-205-cloudtrail-log-file-integrity-validation-enabled
- https://www.nops.io/disabled-cloudtrail-file-integrity-checks/
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v3.0.0_L2.audit:3d0edd210dddf711d3c3013d52018362
- https://www.stream.security/rules/ensure-cloudtrail-log-file-integrity-validation-is-enabled
- https://docs.datadoghq.com/security/default_rules/azr-i96-fmv/
- https://www.clouddefense.ai/compliance-rules/cis-v130/logging/cis-v130-3-2
- https://www.amazonaws.cn/en/cloudtrail/faqs/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html
---

# cloudtrail-log-integrity: CloudTrail Log Integrity Validation not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bxHOkfHZAL3PPV5iNaay6IG5FEIO_QK5zTL7E2s6_LB8xb1j6WCZhLHxq2uMsE59agkKIjlNGu8B42Vbex7HXjijKu8Khnv0snMZ8KvoaQ-JSroBJ2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cloudtrail-log-integrity
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure CloudTrail log file integrity validation is enabled to detect unauthorized file modifications.

## PoC

```yaml
id: cloudtrail-log-integrity
info:
  name: CloudTrail Log Integrity Validation not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure CloudTrail log file integrity validation is enabled to detect unauthorized file modifications.
  impact: |
    Without log file integrity validation, it's harder to detect if CloudTrail logs have been tampered with, potentially hiding malicious activity.
  remediation: |
    Enable log file integrity validation on all CloudTrail trails to ensure the integrity and authenticity of your logs.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudtrail,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].LogFileValidationEnabled'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"The log file integrity validation is not enabled for CloudTrail trail" + trail'
# digest: 4a0a00473045022100db42b4c20d12be50805623fbaab88e9c15567c638ebd384bb98458c0c5d3034d02201378e79dbdd61fabf0a1416326e5047af6e1ac64e10aecd8d091285824f89f32:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-log-integrity-cloudtrail-log-integrity-validation-not-enabled.yaml`](../../pocs/2025/2025_cloudtrail-log-integrity-cloudtrail-log-integrity-validation-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-log-integrity.yaml
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-enabling.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html
- https://help.drata.com/en/articles/10029049-test-205-cloudtrail-log-file-integrity-validation-enabled
- https://www.nops.io/disabled-cloudtrail-file-integrity-checks/
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v3.0.0_L2.audit:3d0edd210dddf711d3c3013d52018362
- https://www.stream.security/rules/ensure-cloudtrail-log-file-integrity-validation-is-enabled
- https://docs.datadoghq.com/security/default_rules/azr-i96-fmv/
- https://www.clouddefense.ai/compliance-rules/cis-v130/logging/cis-v130-3-2
- https://www.amazonaws.cn/en/cloudtrail/faqs/
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-cli.html
