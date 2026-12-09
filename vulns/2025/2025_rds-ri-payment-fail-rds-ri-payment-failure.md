---
title: 'rds-ri-payment-fail: RDS RI Payment Failure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: RDS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-ri-payment-fail.yaml
biupoc_url: https://poc.biu.life/ti/0lfOFEgoowIIJx12paIFtNfxehVBpQ86-vozz56v_xjqyKohWbj9a2x_jcNGnXNPLov3-hGOMyymnCAXrA
references:
- https://repost.aws/knowledge-center/ec2-ri-mismatch
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/reserved-instance-payment-failed.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.html
- https://repost.aws/questions/QUYJiShHbGR3a5kL1n-Pn-5A/how-to-apply-ri-reserved-instance-in-rds-my-ri-is-not-applied
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.WorkingWith.html
- https://mygit.osfipin.com/release/152181209
---

# rds-ri-payment-fail: RDS RI Payment Failure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0lfOFEgoowIIJx12paIFtNfxehVBpQ86-vozz56v_xjqyKohWbj9a2x_jcNGnXNPLov3-hGOMyymnCAXrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：RDS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies failed RDS Reserved Instance purchases due to payment failures, affecting potential cost savings.

## PoC

```yaml
id: rds-ri-payment-fail
info:
  name: RDS RI Payment Failure
  author: princechaddha
  severity: high
  description: |
    Identifies failed RDS Reserved Instance purchases due to payment failures, affecting potential cost savings.
  impact: |
    Prevents utilization of reserved instance discounts, potentially leading to higher operational costs.
  remediation: |
    Review the payment methods on file and retry the reservation purchase for RDS instances to secure discounted rates.
  reference:
    - https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,rds,aws-cloud-config
variables:
  region: "ap-northeast-1"

flow: |
  code(1)
  for(let DBInstances of iterate(template.instances)){
    set("db", DBInstances)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws rds describe-reserved-db-instances --region $region --output json --query 'ReservedDBInstances[*].ReservedDBInstanceId'

    extractors:
      - type: json
        name: snapshots
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws rds describe-reserved-db-instances --region $region --reserved-db-instance-id $db --query 'ReservedDBInstances[*].State'

    matchers:
      - type: word
        words:
          - 'payment-failed'

    extractors:
      - type: dsl
        dsl:
          - '"RDS Reserved Instance purchase has failed for " + db'
# digest: 4a0a00473045022100d63a989e7926fa30b12cfac5678c908f8691f6c11a5aca80f8a5ea39151f9031022047e9ef0242127e070aab8c06b9345f9ab8a7d41a22130b2fc4171e6c67e241c7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rds-ri-payment-fail-rds-ri-payment-failure.yaml`](../../pocs/2025/2025_rds-ri-payment-fail-rds-ri-payment-failure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/rds/rds-ri-payment-fail.yaml
- https://repost.aws/knowledge-center/ec2-ri-mismatch
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/RDS/reserved-instance-payment-failed.html
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.html
- https://repost.aws/questions/QUYJiShHbGR3a5kL1n-Pn-5A/how-to-apply-ri-reserved-instance-in-rds-my-ri-is-not-applied
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithReservedDBInstances.WorkingWith.html
- https://mygit.osfipin.com/release/152181209
