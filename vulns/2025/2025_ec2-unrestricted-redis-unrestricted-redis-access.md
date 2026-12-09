---
title: 'ec2-unrestricted-redis: Unrestricted Redis Access'
cve: ''
severity: 高危
type: ''
vendor: redis
product: ec2-unrestricted-redis
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-redis.yaml
biupoc_url: https://poc.biu.life/ti/lX9qvcNB8lfrkFcz-lWjAc4J8XQGsUt4e8Ad_Na_LUAuZETu856PaygJ5EQcsrhRn-IqF8--nSDOmfpTorU
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-redis-access/
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-redis-port-6379/
- https://support.icompaas.com/support/solutions/articles/62000127018-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-redis-port-6379
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-redis-open
- https://hub.prowler.com/check/ec2_instance_port_redis_exposed_to_internet
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-6379-redis
---

# ec2-unrestricted-redis: Unrestricted Redis Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lX9qvcNB8lfrkFcz-lWjAc4J8XQGsUt4e8Ad_Na_LUAuZETu856PaygJ5EQcsrhRn-IqF8--nSDOmfpTorU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2-unrestricted-redis
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access to Redis cache server instances on TCP port 6379.

## PoC

```yaml
id: ec2-unrestricted-redis
info:
  name: Unrestricted Redis Access
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in Amazon EC2 security groups that allow unrestricted access to Redis cache server instances on TCP port 6379.
  impact: |
    Unrestricted access can expose Redis instances to unauthorized access and potential security breaches.
  remediation: |
    Restrict inbound access to Redis instances by updating EC2 security group rules to allow only specific, trusted IP addresses.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=6379 Name=ip-permission.to-port,Values=6379 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 6379"'
# digest: 490a0046304402201cd866b6dcd97bfabdc89cde93f55c418beb68d4941885b1f237bb07e35a52f002205c1e678bd882e45183616a7e046b167944dd8844fdab58273723ff27e8f8d364:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-redis-unrestricted-redis-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-redis-unrestricted-redis-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-redis.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-redis-access/
- https://orca.security/resources/blog/aws-ec2-instance-allows-public-ingress-access-on-redis-port-6379/
- https://support.icompaas.com/support/solutions/articles/62000127018-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-redis-port-6379
- https://www.intelligentdiscovery.io/controls/ec2/aws-ec2-redis-open
- https://hub.prowler.com/check/ec2_instance_port_redis_exposed_to_internet
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-6379-redis
