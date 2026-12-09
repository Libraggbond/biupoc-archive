---
title: 'ec2-public-ip: Public IP on EC2 Instances'
cve: ''
severity: ''
type: ''
vendor: ''
product: ec2 public ip
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-public-ip.yaml
biupoc_url: https://poc.biu.life/ti/bYIMzWGXtpqLEUx0P-63XiHe2EKRoNiGIcr0lAwGt_zmpxiAif_5-ku-MDlF-IELqE5K_GNf1SXEpgB1YA
references:
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-ip-addresses.html
- https://stackoverflow.com/questions/38679346/get-public-ip-address-on-current-ec2-instance
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/aws-ec2-public-ip.html
- https://serverfault.com/questions/706560/assign-public-ip-not-elastic-ip-after-instance-launched
- https://docs.aws.amazon.com/config/latest/developerguide/ec2-instance-no-public-ip.html
- https://repost.aws/knowledge-center/ec2-associate-static-public-ip
- https://virtualizationreview.com/articles/2020/08/04/ec2-ip-addresses.aspx
- https://medium.com/@ismailkovvuru/mastering-aws-ec2-networking-public-private-elastic-ips-explained-with-real-scenarios-9b4ae8d7a49c
- https://docs.aws.amazon.com/vpc/latest/ipam/view-public-ip-insights.html
---

# ec2-public-ip: Public IP on EC2 Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bYIMzWGXtpqLEUx0P-63XiHe2EKRoNiGIcr0lAwGt_zmpxiAif_5-ku-MDlF-IELqE5K_GNf1SXEpgB1YA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：ec2 public ip
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures Amazon EC2 instances, especially backend ones, do not use public IP addresses to minimize Internet exposure.

## PoC

```yaml
id: ec2-public-ip
info:
  name: Public IP on EC2 Instances
  author: princechaddha
  severity: unknown
  description: |
    Ensures Amazon EC2 instances, especially backend ones, do not use public IP addresses to minimize Internet exposure.
  impact: |
    Instances with public IP addresses are more vulnerable to Internet-based threats, compromising network security.
  remediation: |
    Restrict public IP assignment for EC2 instances, particularly for backend instances. Use private IPs and manage access via AWS VPC and security groups.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing.html#concepts-public-addresses
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let InstancesName of iterate(template.instances)){
    set("ec2instance", InstancesName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-instances --region $region --output json --query 'Reservations[*].Instances[*].InstanceId'

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[].[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-instances --region $region --instance-ids $ec2instance --query "Reservations[*].Instances[*].NetworkInterfaces[*].Association.IpOwnerId[] | []"

    matchers:
      - type: word
        words:
          - "amazon"

    extractors:
      - type: dsl
        dsl:
          - '"The Amazon Instance " + ec2instance + " uses public IP addresses"'
# digest: 4b0a004830460221008dc735d938a4e9110dbaf80a7c1a80c49b5333d9d1f3bbb165c85f6343feeeaa022100ce908b4252ab0899a33fd09d19c8e71996bd6bc867f49e4c86442d1cd7202bd9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-public-ip-public-ip-on-ec2-instances.yaml`](../../pocs/2025/2025_ec2-public-ip-public-ip-on-ec2-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-public-ip.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing.html
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/working-with-ip-addresses.html
- https://stackoverflow.com/questions/38679346/get-public-ip-address-on-current-ec2-instance
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/aws-ec2-public-ip.html
- https://serverfault.com/questions/706560/assign-public-ip-not-elastic-ip-after-instance-launched
- https://docs.aws.amazon.com/config/latest/developerguide/ec2-instance-no-public-ip.html
- https://repost.aws/knowledge-center/ec2-associate-static-public-ip
- https://virtualizationreview.com/articles/2020/08/04/ec2-ip-addresses.aspx
- https://medium.com/@ismailkovvuru/mastering-aws-ec2-networking-public-private-elastic-ips-explained-with-real-scenarios-9b4ae8d7a49c
- https://docs.aws.amazon.com/vpc/latest/ipam/view-public-ip-insights.html
