---
title: 'unrestricted-ssh-access: Unrestricted - SSH Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: unrestricted ssh access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unrestricted-ssh-access.yaml
biupoc_url: https://poc.biu.life/ti/-t_OVEQ_tE17fYZ8kdlxyHiVnvrtZwYBCZ3l6lqKpfg3Ipxdc4sP9yN0WYKcHqwJpLz3l-Os5M0ndivlTpI
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://repost.aws/articles/ARVnhluhwQRgqejD5zA6NvyA/detecting-ec2-instances-exposed-to-unrestricted-ssh-access
- https://www.binadox.com/blog/binadox-article-unrestricted-ssh-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-ssh.html
- https://deepsource.com/directory/terraform/issues/TF-S1010
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-22-ssh
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/oci/OCI-Networking/unrestricted-ssh-access.html
---

# unrestricted-ssh-access: Unrestricted - SSH Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-t_OVEQ_tE17fYZ8kdlxyHiVnvrtZwYBCZ3l6lqKpfg3Ipxdc4sP9yN0WYKcHqwJpLz3l-Os5M0ndivlTpI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：unrestricted ssh access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unrestricted SSH access allows anyone on the internet to attempt connections to your instance over port 22, posing a risk of brute force attacks, unauthorized access, and exploitation of SSH vulnerabilities. Limiting access to trusted IPs is essential to secure your instance.

## PoC

```yaml
id: unrestricted-ssh-access

info:
  name: Unrestricted - SSH Access
  author: DhiyaneshDK
  severity: high
  description: |
    Unrestricted SSH access allows anyone on the internet to attempt connections to your instance over port 22, posing a risk of brute force attacks, unauthorized access, and exploitation of SSH vulnerabilities. Limiting access to trusted IPs is essential to secure your instance.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ECS/unrestricted-ssh-access.html
    - https://www.alibabacloud.com/help/en/ecs/use-cases/best-practices-of-the-security-group
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,ecs

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let SecurityGroupId of iterate(template.securitygroup)){
    set("securitygroup", SecurityGroupId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun ecs DescribeSecurityGroups --RegionId $region

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.SecurityGroups.SecurityGroup[].SecurityGroupId'

  - engine:
      - sh
      - bash
    source: |
      aliyun ecs DescribeSecurityGroupAttribute --SecurityGroupId "$securitygroup" --Direction ingress --RegionId $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"IpProtocol": "TCP"'
          - '"PortRange": "22/22"'
          - '"SourceCidrIp": "0.0.0.0/0"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'securitygroup + " contains Unrestricted SSH Access"'
# digest: 4a0a00473045022078d2940e35439fb3d9447ac4fe8aa08ec376448ea3458f938bdbf7159089aa8c022100f9751047f3976afb22ed1b7db9d481f2cee00cfe1513dcc4e53818e0df7451c7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unrestricted-ssh-access-unrestricted-ssh-access.yaml`](../../pocs/2025/2025_unrestricted-ssh-access-unrestricted-ssh-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unrestricted-ssh-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-ssh-access.html
- https://repost.aws/articles/ARVnhluhwQRgqejD5zA6NvyA/detecting-ec2-instances-exposed-to-unrestricted-ssh-access
- https://www.binadox.com/blog/binadox-article-unrestricted-ssh-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/restricted-ssh.html
- https://deepsource.com/directory/terraform/issues/TF-S1010
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-22-ssh
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/oci/OCI-Networking/unrestricted-ssh-access.html
