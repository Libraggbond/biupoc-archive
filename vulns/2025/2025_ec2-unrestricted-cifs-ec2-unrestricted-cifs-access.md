---
title: 'ec2-unrestricted-cifs: EC2 Unrestricted CIFS Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EC2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-cifs.yaml
biupoc_url: https://poc.biu.life/ti/svGNWeD9CN1HRzu8_yTmfi_gybKpcnvS4o3hYAih6aUehnlV5vUt6e2DN6Jal1Od4ZXSGQJvcVWftq_oREvoOZ8s
references:
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v4.0.1_L1.audit:ec0fa1879918839e003d6e7322c7c33d
- https://hub.flowpipe.io/mods/turbot/aws_cis/pipelines/aws_cis.pipeline.cis_v400_5_1_2
- https://gsl.dome9.com/D9.AWS.NET.1020.html
- https://www.cloudanix.com/blog/top-13-aws-ec2-misconfigurations-to-avoid-in-2022
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://support.icompaas.com/support/solutions/articles/62000233121-5-1-2-ensure-cifs-access-is-restricted-to-trusted-networks-to-prevent-unauthorized-access-manual-
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-cifs-access.html
- https://cloud-kb.sentinelone.com/public-cifs
- https://gist.github.com/davidmoremad/e5721ff2fc8d340b08cee2f6b33a242c
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-cifs.yaml
---

# ec2-unrestricted-cifs: EC2 Unrestricted CIFS Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/svGNWeD9CN1HRzu8_yTmfi_gybKpcnvS4o3hYAih6aUehnlV5vUt6e2DN6Jal1Od4ZXSGQJvcVWftq_oREvoOZ8s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EC2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for inbound rules in Amazon EC2 security groups allowing unrestricted access (0.0.0.0/0 or ::/0) on TCP port 445, used for CIFS/SMB file sharing, posing a high security risk.

## PoC

```yaml
id: ec2-unrestricted-cifs
info:
  name: EC2 Unrestricted CIFS Access
  author: princechaddha
  severity: critical
  description: |
    Checks for inbound rules in Amazon EC2 security groups allowing unrestricted access (0.0.0.0/0 or ::/0) on TCP port 445, used for CIFS/SMB file sharing, posing a high security risk.
  impact: |
    Unrestricted CIFS access can expose EC2 instances to unwanted external access, increasing the risk of data breaches and unauthorized control over resources.
  remediation: |
    Restrict inbound access on TCP port 445 to known IPs or ranges. Regularly review security group configurations to ensure compliance with security policies.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-security-groups --region $region --filters Name=ip-permission.from-port,Values=445 Name=ip-permission.to-port,Values=445 Name=ip-permission.cidr,Values='0.0.0.0/0' Name=ip-permission.ipv6-cidr,Values='::/0' --output json --query 'SecurityGroups[*].GroupId'

    extractors:
      - type: json
        name: securitygroup
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'securitygroup + " security group(s) alows unrestricted access (0.0.0.0/0 or ::/0) on TCP port 445"'
# digest: 4a0a0047304502210097f5bd76a88837f9b5e95e8e80f5995cd3c54f0a3469731fb144c5d69323f26a022007272036cbffa31f0e1fb4ecbc160686740a8a5f341656b6cc8189394a387690:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-unrestricted-cifs-ec2-unrestricted-cifs-access.yaml`](../../pocs/2025/2025_ec2-unrestricted-cifs-ec2-unrestricted-cifs-access.yaml)


## 参考链接

- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v4.0.1_L1.audit:ec0fa1879918839e003d6e7322c7c33d
- https://hub.flowpipe.io/mods/turbot/aws_cis/pipelines/aws_cis.pipeline.cis_v400_5_1_2
- https://gsl.dome9.com/D9.AWS.NET.1020.html
- https://www.cloudanix.com/blog/top-13-aws-ec2-misconfigurations-to-avoid-in-2022
- https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html
- https://support.icompaas.com/support/solutions/articles/62000233121-5-1-2-ensure-cifs-access-is-restricted-to-trusted-networks-to-prevent-unauthorized-access-manual-
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EC2/unrestricted-cifs-access.html
- https://cloud-kb.sentinelone.com/public-cifs
- https://gist.github.com/davidmoremad/e5721ff2fc8d340b08cee2f6b33a242c
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-unrestricted-cifs.yaml
