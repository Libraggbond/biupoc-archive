---
title: 'unrestricted-rdp-access: Unrestricted - RDP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Unrestricted RDP Access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unrestricted-rdp-access.yaml
biupoc_url: https://poc.biu.life/ti/DTl0kmkXGdo8gyQ7Cf3GqDQoeLEyJq4OG39sEtJLJJdzhXfpEychRWLzni1Ib9DxotsKd8MUJMWAN-3zJzY
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-rdp-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-rdp-access/
- https://security.snyk.io/rules/cloud/SNYK-CC-00376
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/oci/OCI-Networking/unrestricted-rdp-access.html
- https://deepsource.com/directory/terraform/issues/TF-S1009
- https://fastneuron.com/forum/showthread.php?tid=7951
- https://www.reddit.com/r/sysadmin/comments/1abj33u/restricted_admin_vs_unrestricted_rdp/
- https://support.icompaas.com/support/solutions/articles/62000233011-3-7-ensure-that-rdp-access-is-restricted-from-the-internet-automated-
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-3389-rdp
- https://docs.kertos.io/en/article/verify-that-rdp-access-from-the-internet-is-evaluated-and-restricted
---

# unrestricted-rdp-access: Unrestricted - RDP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DTl0kmkXGdo8gyQ7Cf3GqDQoeLEyJq4OG39sEtJLJJdzhXfpEychRWLzni1Ib9DxotsKd8MUJMWAN-3zJzY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Unrestricted RDP Access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unrestricted RDP (Remote Desktop Protocol) access allows anyone on the internet to attempt to connect to your instance using port 3389, which is commonly used for RDP. This can expose the instance to potential brute force attacks, unauthorized access attempts, and exploitation of vulnerabilities in the RDP service.

## PoC

```yaml
id: unrestricted-rdp-access

info:
  name: Unrestricted - RDP Access
  author: DhiyaneshDK
  severity: high
  description: |
    Unrestricted RDP (Remote Desktop Protocol) access allows anyone on the internet to attempt to connect to your instance using port 3389, which is commonly used for RDP. This can expose the instance to potential brute force attacks, unauthorized access attempts, and exploitation of vulnerabilities in the RDP service.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-ECS/unrestricted-rdp-access.html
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
          - '"PortRange": "3389/3389"'
          - '"SourceCidrIp": "0.0.0.0/0"'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - 'securitygroup + " contains Unrestricted RDP Access"'
# digest: 4b0a0048304602210083f03472a0f1275e78b08fc4b68bde30bca25b86d874e0b7f53691e7259a9574022100aff7788972912f8e416e28adb1e05a94f601b3c5904ac26e5ad79f69ed46cc39:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unrestricted-rdp-access-unrestricted-rdp-access.yaml`](../../pocs/2025/2025_unrestricted-rdp-access-unrestricted-rdp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/ecs/unrestricted-rdp-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-rdp-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-rdp-access/
- https://security.snyk.io/rules/cloud/SNYK-CC-00376
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/oci/OCI-Networking/unrestricted-rdp-access.html
- https://deepsource.com/directory/terraform/issues/TF-S1009
- https://fastneuron.com/forum/showthread.php?tid=7951
- https://www.reddit.com/r/sysadmin/comments/1abj33u/restricted_admin_vs_unrestricted_rdp/
- https://support.icompaas.com/support/solutions/articles/62000233011-3-7-ensure-that-rdp-access-is-restricted-from-the-internet-automated-
- https://www.stream.security/rules/ensure-there-is-no-unrestricted-inbound-access-to-tcp-port-3389-rdp
- https://docs.kertos.io/en/article/verify-that-rdp-access-from-the-internet-is-evaluated-and-restricted
