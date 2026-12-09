---
title: 'iam-key-rotation-90days: IAM Access Key Rotation - 90-Day Policy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iam-key-rotation-90days
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-key-rotation-90days.yaml
biupoc_url: https://poc.biu.life/ti/ahC_ZRDyEC3Nq2mQp6-Z-QXSLgtYsXGJnOIrUQKVw5S8Qp5ylRBpwNs3p9LoGM_stzvl-818oPYr4k63bY3_GIWSvmLcAeeMcYcNTVAvKTABhhw
references:
- https://docs.aws.amazon.com/config/latest/developerguide/access-keys-rotated.html
- https://www.stream.security/rules/ensure-access-keys-are-rotated-every-90-days-or-less
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:eac7dffb1e4bf37ac60384a3ae553903
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/access-keys-rotated-90-days.html
- https://orca.security/resources/blog/access-keys-rotation-90-days/
- https://repost.aws/selections/KPvXo5DmagRJ61BpYX9fiqhA/iam-access-key-rotation
- https://www.binadox.com/blog/binadox-article-access-keys-rotated-45-days/
- https://aws.amazon.com/blogs/mt/managing-aged-access-keys-through-aws-config-remediations/
- https://github.com/aws-samples/aws-iam-access-key-auto-rotation
- https://support.icompaas.com/support/solutions/articles/62000234208-1-13-ensure-access-keys-are-rotated-every-90-days-or-less-automated-
---

# iam-key-rotation-90days: IAM Access Key Rotation - 90-Day Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ahC_ZRDyEC3Nq2mQp6-Z-QXSLgtYsXGJnOIrUQKVw5S8Qp5ylRBpwNs3p9LoGM_stzvl-818oPYr4k63bY3_GIWSvmLcAeeMcYcNTVAvKTABhhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iam-key-rotation-90days
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if IAM user access keys are rotated every 90 days to minimize accidental exposures and unauthorized access risks

## PoC

```yaml
id: iam-key-rotation-90days
info:
  name: IAM Access Key Rotation - 90-Day Policy
  author: princechaddha
  severity: high
  description: |
    Checks if IAM user access keys are rotated every 90 days to minimize accidental exposures and unauthorized access risks
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/list-access-keys.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,iam,aws-cloud-config

flow: |
  code(1)
  for(let UserName of iterate(template.users)){
    set("user", UserName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam list-users --query 'Users[*].UserName'

    extractors:
      - type: json # type of the extractor
        internal: true
        name: users
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws iam list-access-keys --user-name $user | jq -r '.AccessKeyMetadata[] | select((.CreateDate[:-6] | strptime("%Y-%m-%dT%H:%M:%S") | mktime) < (now - (90 * 86400))) | .AccessKeyId'

    extractors:
      - type: regex # type of the extractor
        name: accesskey
        internal: true
        regex:
          - '^AK.*'

      - type: dsl
        dsl:
          - '"The IAM Key " + accesskey +" is older than 90 days"'
# digest: 4a0a00473045022100e90f73a196e9980949409a04622586e6c0660d975518a7732b47daa801ade42602205663a51d2ff3a743df75b3aef36c5d2306613a8e614c4904f5d5ddbf19e894b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-key-rotation-90days-iam-access-key-rotation-90-day-policy.yaml`](../../pocs/2025/2025_iam-key-rotation-90days-iam-access-key-rotation-90-day-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-key-rotation-90days.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/access-keys-rotated.html
- https://www.stream.security/rules/ensure-access-keys-are-rotated-every-90-days-or-less
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v7.0.0_L1.audit:eac7dffb1e4bf37ac60384a3ae553903
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/IAM/access-keys-rotated-90-days.html
- https://orca.security/resources/blog/access-keys-rotation-90-days/
- https://repost.aws/selections/KPvXo5DmagRJ61BpYX9fiqhA/iam-access-key-rotation
- https://www.binadox.com/blog/binadox-article-access-keys-rotated-45-days/
- https://aws.amazon.com/blogs/mt/managing-aged-access-keys-through-aws-config-remediations/
- https://github.com/aws-samples/aws-iam-access-key-auto-rotation
- https://support.icompaas.com/support/solutions/articles/62000234208-1-13-ensure-access-keys-are-rotated-every-90-days-or-less-automated-
