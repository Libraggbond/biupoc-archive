---
title: 'unrestricted-admin-ports: Unrestricted Admin Port Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: unrestricted-admin-ports
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/unrestricted-admin-ports.yaml
biupoc_url: https://poc.biu.life/ti/ve_rt9xbJwKKXXxEdqu5MULUJ6NdMjrHVftajbM81SQ6PO-ttVAvHgZrImKzS2SSLMLELDMd9BnJMS2YWQb3nXrgmQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/unrestricted-admin-ports.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/acl-inbound-access-on-admin-ports.html
- https://www.plerion.com/cloud-knowledge-base/no-security-groups-allow-ingress-from-0-0-0-0-0-to-remote-server
- https://orca.security/resources/blog/security-group-allows-unrestricted-inbound-traffic/
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-common-ports.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
- https://mygit.osfipin.com/release/152181209
- https://www.acldigital.com/blogs/top-cloud-security-risks-threats-and-challenges-ways-mitigate-them
---

# unrestricted-admin-ports: Unrestricted Admin Port Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ve_rt9xbJwKKXXxEdqu5MULUJ6NdMjrHVftajbM81SQ6PO-ttVAvHgZrImKzS2SSLMLELDMd9BnJMS2YWQb3nXrgmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：unrestricted-admin-ports
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for unrestricted ingress on TCP ports 22 (SSH) and 3389 (RDP) in Amazon VPC NACLs, exposing remote server administration to potentially malicious traffic.

## PoC

```yaml
id: unrestricted-admin-ports
info:
  name: Unrestricted Admin Port Access
  author: princechaddha
  severity: high
  description: |
    Checks for unrestricted ingress on TCP ports 22 (SSH) and 3389 (RDP) in Amazon VPC NACLs, exposing remote server administration to potentially malicious traffic.
  impact: |
    Allows unrestricted remote access, increasing the risk of unauthorized access and potential compromise.
  remediation: |
    Restrict access to ports 22 and 3389 to trusted IPs or IP ranges to adhere to the Principle of Least Privilege (POLP).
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
         aws ec2 describe-network-acls --region $region --network-acl-ids $naclid --query 'NetworkAcls[*].Entries[?(RuleAction==`allow`) && (Egress==`false`)] | []' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "0.0.0.0/0"
          - "CidrBlock"
        condition: and

      - type: word
        words:
          - "22"
          - "3389"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Access to the VPC subnets associated with your NACL " + naclid + " is not restricted."'
# digest: 490a00463044022014f1d1f13b7858c0c82e35525357ead3e90d95fdb5cdba6b2c5da7d8812c93ae02200c7b6cf3b3c92d03d233728479101c3b98c16251834adbe4eed5f32f2c766c00:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unrestricted-admin-ports-unrestricted-admin-port-access.yaml`](../../pocs/2025/2025_unrestricted-admin-ports-unrestricted-admin-port-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/unrestricted-admin-ports.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/acl-inbound-access-on-admin-ports.html
- https://www.plerion.com/cloud-knowledge-base/no-security-groups-allow-ingress-from-0-0-0-0-0-to-remote-server
- https://orca.security/resources/blog/security-group-allows-unrestricted-inbound-traffic/
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-common-ports.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
- https://mygit.osfipin.com/release/152181209
- https://www.acldigital.com/blogs/top-cloud-security-risks-threats-and-challenges-ways-mitigate-them
