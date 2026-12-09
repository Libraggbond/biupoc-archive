---
title: 'nacl-open-inbound: Open Inbound NACL Traffic'
cve: ''
severity: 中危
type: ''
vendor: ''
product: nacl-open-inbound
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nacl-open-inbound.yaml
biupoc_url: https://poc.biu.life/ti/Bh4YgHtbMEZyhdSEpxgLg5tULUSprLVNnoBAytIlqGFgh_ECAcdhM3tION_lTUj0k_8sr7VM9sPbVzv9lps
references:
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/network-acl-inbound-traffic-all-ports.html
- https://medium.com/@neilclarkaws/aws-security-groups-nacls-and-network-firewall-part-1-nacls-ddf66e67ef01
- https://repost.aws/questions/QUAsMdWRKHTNuG-fm_u_oQ3w/nat-gateway-and-default-inbound-nacl
- https://oneuptime.com/blog/post/2026-02-12-network-acls-subnet-level-security/view
- https://www.algosec.com/blog/using-aws-security-groups-nacls-advanced-traffic-filtering-cloud
- https://www.binadox.com/blog/binadox-article-network-acl-inbound-traffic-all-ports/
- https://www.scaler.com/topics/nacls-aws/
- https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html
- https://aws.plainenglish.io/security-groups-and-network-access-control-lists-nacls-in-aws-474e326208ce
---

# nacl-open-inbound: Open Inbound NACL Traffic

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bh4YgHtbMEZyhdSEpxgLg5tULUSprLVNnoBAytIlqGFgh_ECAcdhM3tION_lTUj0k_8sr7VM9sPbVzv9lps) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：nacl-open-inbound
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for Amazon VPC Network ACLs with inbound rules allowing traffic from all IPs across all ports, increasing the risk of unauthorized access.

## PoC

```yaml
id: nacl-open-inbound
info:
  name: Open Inbound NACL Traffic
  author: princechaddha
  severity: medium
  description: |
    Checks for Amazon VPC Network ACLs with inbound rules allowing traffic from all IPs across all ports, increasing the risk of unauthorized access.
  impact: |
    Allows unrestricted access to resources within the subnet, potentially exposing sensitive data or services to unauthorized users.
  remediation: |
    Restrict Network ACL inbound rules to only allow necessary IP ranges and ports as per the Principle of Least Privilege.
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
         aws ec2 describe-network-acls --region $region --network-acl-ids $naclid --query 'NetworkAcls[*].Entries[?(RuleAction==`allow`) && (Egress==`false`)] | []'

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
# digest: 4a0a00473045022038258a9ed742e00db36fcc2c517562a509834fddfd0ff2f229c0de8ce3d93038022100f1b4b3278f9e9987c7aa831106f107e16c7053eff871cc90f2cd512eda8671d1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nacl-open-inbound-open-inbound-nacl-traffic.yaml`](../../pocs/2025/2025_nacl-open-inbound-open-inbound-nacl-traffic.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nacl-open-inbound.yaml
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/network-acl-inbound-traffic-all-ports.html
- https://medium.com/@neilclarkaws/aws-security-groups-nacls-and-network-firewall-part-1-nacls-ddf66e67ef01
- https://repost.aws/questions/QUAsMdWRKHTNuG-fm_u_oQ3w/nat-gateway-and-default-inbound-nacl
- https://oneuptime.com/blog/post/2026-02-12-network-acls-subnet-level-security/view
- https://www.algosec.com/blog/using-aws-security-groups-nacls-advanced-traffic-filtering-cloud
- https://www.binadox.com/blog/binadox-article-network-acl-inbound-traffic-all-ports/
- https://www.scaler.com/topics/nacls-aws/
- https://docs.aws.amazon.com/vpc/latest/userguide/nacl-rules.html
- https://aws.plainenglish.io/security-groups-and-network-access-control-lists-nacls-in-aws-474e326208ce
