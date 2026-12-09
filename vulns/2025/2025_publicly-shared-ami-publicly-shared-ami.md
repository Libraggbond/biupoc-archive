---
title: 'publicly-shared-ami: Publicly Shared AMI'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Publicly Shared AMI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/publicly-shared-ami.yaml
biupoc_url: https://poc.biu.life/ti/mfbG975Ea3sL4lwT3CPuI5sIK6uB7QMQu9CV-VafEFfDHBy0MISmS2cMYTTXQfjL6yZQ32w-xQ
references:
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-intro.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/ami-publicly-shared/
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/web-tier-ami-publicly-shared.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/publicly-shared-ami.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/usingsharedamis-finding.html
- https://oneuptime.com/blog/post/2026-02-12-share-ami-across-aws-accounts/view
- https://www.binadox.com/blog/binadox-article-publicly-shared-ami/
- https://github.com/elastic/aws-ami-share
---

# publicly-shared-ami: Publicly Shared AMI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mfbG975Ea3sL4lwT3CPuI5sIK6uB7QMQu9CV-VafEFfDHBy0MISmS2cMYTTXQfjL6yZQ32w-xQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Publicly Shared AMI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Amazon Machine Images (AMIs) are publicly shared, potentially exposing sensitive data.

## PoC

```yaml
id: publicly-shared-ami
info:
  name: Publicly Shared AMI
  author: princechaddha
  severity: medium
  description: |
    Checks if Amazon Machine Images (AMIs) are publicly shared, potentially exposing sensitive data.
  impact: |
    Public sharing of AMIs can lead to unauthorized access and compromise of sensitive information contained within these images.
  remediation: |
    Restrict AMI sharing to specific, trusted AWS accounts and ensure they are not publicly accessible.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,ami,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let AmiName of iterate(template.amis)){
    set("ami", AmiName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-images --region $region --owners self --output json --query 'Images[*].ImageId' --output json

    extractors:
      - type: json
        name: amis
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-images --region $region --image-ids $ami --owners self --query 'Images[*].Public'

    matchers:
      - type: word
        words:
          - "true"

    extractors:
      - type: dsl
        dsl:
          - 'ami + " AMI is publically shared"'
# digest: 4a0a004730450220079156e39eca92cef40132a9da44be38cfb477558fd0249172888db782cba85402210092d8436f349fa51e1a63172e942b54b96af4482e623628435ece05e81c560ba1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_publicly-shared-ami-publicly-shared-ami.yaml`](../../pocs/2025/2025_publicly-shared-ami-publicly-shared-ami.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/publicly-shared-ami.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-intro.html
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/ami-publicly-shared/
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sharingamis-explicit.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/web-tier-ami-publicly-shared.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/publicly-shared-ami.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/usingsharedamis-finding.html
- https://oneuptime.com/blog/post/2026-02-12-share-ami-across-aws-accounts/view
- https://www.binadox.com/blog/binadox-article-publicly-shared-ami/
- https://github.com/elastic/aws-ami-share
