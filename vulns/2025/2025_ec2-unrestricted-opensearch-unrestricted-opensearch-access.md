---
title: 'ec2-unrestricted-opensearch: Unrestricted OpenSearch Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2 Unrestricted OpenSearch
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-opensearch.yaml
biupoc_url: https://poc.biu.life/ti/S5_nV_fIKymq5CCOtWMFqN47QmnINHKw_DPn5rk0d4teOrT9Lut-8YWmeND1uIazk2ZMdal38OTGD_7zZngEXzR58IY4
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-opensearch-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-opensearch-access.html
- https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html
- https://docs.aws.amazon.com/config/latest/developerguide/opensearch-access-control-enabled.html
- https://support.icompaas.com/support/solutions/articles/62000236226-ensure-amazon-opensearch-elasticsearch-domains-are-not-set-as-public-or-have-open-policy-access
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-iam-policies/bc-aws-2-52
---

# ec2-unrestricted-opensearch: Unrestricted OpenSearch Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S5_nV_fIKymq5CCOtWMFqN47QmnINHKw_DPn5rk0d4teOrT9Lut-8YWmeND1uIazk2ZMdal38OTGD_7zZngEXzR58IY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2 Unrestricted OpenSearch
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks EC2 security groups for inbound rules allowing unrestricted access to OpenSearch on TCP port 9200. Restricts access to essential IP addresses only.

## PoC

```yaml
id: ec2-unrestricted-opensearch
info:
  name: Unrestricted OpenSearch Access
  author: princechaddha
  severity: critical
  description: |
    Checks EC2 security groups for inbound rules allowing unrestricted access to OpenSearch on TCP port 9200. Restricts access to essential IP addresses only.
  impact: |
    Unrestricted access to OpenSearch can lead to unauthorized data access, modification, or denial of service attacks.
  remediation: |
    Modify EC2 security group rules to limit access to TCP port 9200 for OpenSearch, allowing only necessary IPs, implementing the principle of least privilege.
  reference:
    - https://en.wikipedia.org/wiki/OpenSearch
  tags: cloud,devops,aws,amazon,opensearch,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=9200 Name=ip-permission.to-port,Values=9200 Name=ip-permission.cidr,Values='0.0.0.0/0 or ::/0' --query 'SecurityGroups[*].GroupId' --output json

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 9200"'
# digest: 490a0046304402200fc896d983f1c75401ea458a364af62585640d879ba6c6b5993974424017ac7a02206f226c824f454bf1d911e61c6fc38f04e610a70bab8b8049164aea7fb19052e7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-opensearch-unrestricted-opensearch-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-opensearch-unrestricted-opensearch-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-opensearch.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-opensearch-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-opensearch-access.html
- https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html
- https://docs.aws.amazon.com/config/latest/developerguide/opensearch-access-control-enabled.html
- https://support.icompaas.com/support/solutions/articles/62000236226-ensure-amazon-opensearch-elasticsearch-domains-are-not-set-as-public-or-have-open-policy-access
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-iam-policies/bc-aws-2-52
