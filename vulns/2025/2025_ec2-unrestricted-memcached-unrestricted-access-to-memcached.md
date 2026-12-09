---
title: 'ec2-unrestricted-memcached: Unrestricted Access to Memcached'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ec2 unrestricted memcached
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-memcached.yaml
biupoc_url: https://poc.biu.life/ti/viALcafMPCUkikdV33rOnBXKc7-CqlRsNTRJvbZbC_40S9XghFrAIzX-LeIZvw_l4_J2QCLO-Y5a7y85hPZC43JaVt-0
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-memcache-access/
- https://orca.security/resources/blog/ec2-instance-allows-inbound-access-to-udp-port-11211-memcached/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-memcache-access.html
- https://support.icompaas.com/support/solutions/articles/62000127021-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-memcached-port-11211
- https://gsl.dome9.com/D9.GCP.CAM.47.html
- https://fixinventory.org/how-to-guides/security/networking/find-aws-ec2-security-groups-allowing-all-inbound-traffic-on-default-memcached-ports
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-udp-port-11211-memcached
- https://mygit.osfipin.com/release/152181209
- https://www.reddit.com/r/aws/comments/5pasmx/memcached_running_but_ec2_security_group_settings/
---

# ec2-unrestricted-memcached: Unrestricted Access to Memcached

> 数据来源：[BiuPoC](https://poc.biu.life/ti/viALcafMPCUkikdV33rOnBXKc7-CqlRsNTRJvbZbC_40S9XghFrAIzX-LeIZvw_l4_J2QCLO-Y5a7y85hPZC43JaVt-0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ec2 unrestricted memcached
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects unrestricted inbound access to Memcached on Amazon EC2 instances, which can lead to cache poisoning, unauthorized access, and DDoS attacks.

## PoC

```yaml
id: ec2-unrestricted-memcached
info:
  name: Unrestricted Access to Memcached
  author: princechaddha
  severity: critical
  description: |
    Detects unrestricted inbound access to Memcached on Amazon EC2 instances, which can lead to cache poisoning, unauthorized access, and DDoS attacks.
  impact: |
    Unrestricted access increases the risk of cache poisoning, unauthorized data access, and potential DDoS attacks on the Memcached server.
  remediation: |
    Restrict inbound access to Memcached by updating EC2 security group rules to allow only trusted IPs to connect on TCP/UDP port 11211.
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
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=11211 Name=ip-permission.to-port,Values=11211 Name=ip-permission.cidr,Values='0.0.0.0/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 11211"'
# digest: 4a0a00473045022100bdeb933cb3e42cbb6599207000e595d0cd58d4321fa615ffa506cc1cf41424bf02202403467ee782ccd57ddb6b1810e7d3dfcadcd55232c1fa8846365af53448e1c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-memcached-unrestricted-access-to-memcached.yaml`](../../pocs/2025/2025_ec2-unrestricted-memcached-unrestricted-access-to-memcached.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-memcached.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-memcache-access/
- https://orca.security/resources/blog/ec2-instance-allows-inbound-access-to-udp-port-11211-memcached/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-memcache-access.html
- https://support.icompaas.com/support/solutions/articles/62000127021-ensure-security-groups-do-not-allow-unrestricted-ingress-access-to-memcached-port-11211
- https://gsl.dome9.com/D9.GCP.CAM.47.html
- https://fixinventory.org/how-to-guides/security/networking/find-aws-ec2-security-groups-allowing-all-inbound-traffic-on-default-memcached-ports
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-udp-port-11211-memcached
- https://mygit.osfipin.com/release/152181209
- https://www.reddit.com/r/aws/comments/5pasmx/memcached_running_but_ec2_security_group_settings/
