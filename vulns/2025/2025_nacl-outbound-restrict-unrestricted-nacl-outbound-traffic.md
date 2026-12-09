---
title: 'nacl-outbound-restrict: Unrestricted NACL Outbound Traffic'
cve: ''
severity: 中危
type: ''
vendor: ''
product: nacl outbound restrict
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nacl-outbound-restrict.yaml
biupoc_url: https://poc.biu.life/ti/dF2L--m39e-j8UUShj8SBq6flS_YGnEo2vhfVroYuQc8m5aBF9zyhhsth7diCDM2UGNYC_YU6jMmaZnAHGiFIHUIVcwD2A
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/network-acl-outbound-traffic-all-ports.html
- https://www.binadox.com/blog/binadox-article-network-acl-outbound-traffic-all-ports/
- https://cloud-kb.sentinelone.com/unrestricted-network-acl-outbound-traffic
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- https://www.algosec.com/blog/using-aws-security-groups-nacls-advanced-traffic-filtering-cloud
- https://dzone.com/articles/5-not-to-ignore-best-practices-for-aws-nacls-netwo
- https://accendnetworks.com/2023/12/12/understanding-aws-acl-controlling-subnet-traffic/
---

# nacl-outbound-restrict: Unrestricted NACL Outbound Traffic

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dF2L--m39e-j8UUShj8SBq6flS_YGnEo2vhfVroYuQc8m5aBF9zyhhsth7diCDM2UGNYC_YU6jMmaZnAHGiFIHUIVcwD2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：nacl outbound restrict
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for Amazon VPC NACLs allowing outbound traffic to all ports, recommending restriction to necessary ports only.

## PoC

```yaml
id: nacl-outbound-restrict
info:
  name: Unrestricted NACL Outbound Traffic
  author: princechaddha
  severity: medium
  description: |
    Checks for Amazon VPC NACLs allowing outbound traffic to all ports, recommending restriction to necessary ports only.
  impact: |
    Potential for data exfiltration or unauthorized access if outbound traffic is not properly restricted.
  remediation: |
    Modify NACL outbound rules to limit traffic to only the ports required for legitimate business needs.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,vpc,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let NACLIDs of iterate(template.nacls)){
    set("naclid", NACLIDs)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-network-acls --region $region --query 'NetworkAcls[*].NetworkAclId' --output json

    extractors:
      - type: json
        name: nacls
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-network-acls --region $region --network-acl-ids $naclid --query 'NetworkAcls[*].Entries[?(RuleAction==`allow`) && (Egress==`true`)] | []'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "allow"
        condition: and

      - type: word
        words:
          - "PortRange"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Access to the VPC subnets associated with your NACL " + naclid + " is not restricted."'
# digest: 4b0a00483046022100ce482b003459f45bc6149998a48727c1dd29cf9783b3f357d98d64f04feb0440022100fe8cced5276dcc12d9a34f7b07db1adcd9a17398b40c7eba359ea07905738165:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nacl-outbound-restrict-unrestricted-nacl-outbound-traffic.yaml`](../../pocs/2025/2025_nacl-outbound-restrict-unrestricted-nacl-outbound-traffic.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nacl-outbound-restrict.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/network-acl-outbound-traffic-all-ports.html
- https://www.binadox.com/blog/binadox-article-network-acl-outbound-traffic-all-ports/
- https://cloud-kb.sentinelone.com/unrestricted-network-acl-outbound-traffic
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- https://www.algosec.com/blog/using-aws-security-groups-nacls-advanced-traffic-filtering-cloud
- https://dzone.com/articles/5-not-to-ignore-best-practices-for-aws-nacls-netwo
- https://accendnetworks.com/2023/12/12/understanding-aws-acl-controlling-subnet-traffic/
