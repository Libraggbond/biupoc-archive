---
title: 's3-protection-disabled: GuardDuty S3 Protection - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: GuardDuty S3 Protection
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/guardduty/s3-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/tU0L_7SFF0_w27xGJJmVJXbBR99UsHEneELQc0YBgy6GQr1BoxX3uXgt14dXfIHq7R3DEUgnkbuQ81F8_2gtVmAzT_mkoQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-aws-compliance/controls/control.guardduty_detector_s3_protection_enabled
- https://docs.aws.amazon.com/guardduty/latest/ug/s3-protection.html
- https://github.com/projectdiscovery/nuclei-templates
- https://cyberalert.com.pl/articles/iam-audit-multicloud-shinyhunters-2026-en.html
- https://docs.aws.amazon.com/guardduty/latest/ug/disable-malware-s3-protected-bucket.html
- https://github.com/k-paulius/aws-security-baseline/blob/main/guardduty/scripts/README.md
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-aws-compliance/queries/guardduty_detector_s3_protection_enabled
- https://docs.aws.amazon.com/guardduty/latest/ug/gdu-malware-protection-s3.html
---

# s3-protection-disabled: GuardDuty S3 Protection - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tU0L_7SFF0_w27xGJJmVJXbBR99UsHEneELQc0YBgy6GQr1BoxX3uXgt14dXfIHq7R3DEUgnkbuQ81F8_2gtVmAzT_mkoQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：GuardDuty S3 Protection
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the S3 Protection feature is enabled for your Amazon GuardDuty detectors.

## PoC

```yaml
id: s3-protection-disabled

info:
  name: GuardDuty S3 Protection - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the S3 Protection feature is enabled for your Amazon GuardDuty detectors.
  impact: |
    GuardDuty S3 Protection disabled increases the risk of undetected malicious activities, such as unauthorized access or data exfiltration, within S3 buckets.
  remediation: |
    Enable GuardDuty S3 Protection by configuring it in the GuardDuty console or via AWS CLI to monitor S3 buckets for unauthorized access and malicious activities.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/GuardDuty/enable-s3-protection.html
    - https://docs.aws.amazon.com/guardduty/latest/ug/s3-protection.html
  tags: cloud,devops,aws,amazon,guardduty,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DetectorIds of iterate(template.detectors)){
    set("detector", DetectorIds)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws guardduty list-detectors --region $region --query 'DetectorIds' --output json

    extractors:
      - type: json
        name: detectors
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws guardduty get-detector --region $region --detector-id "$detector" --query 'DataSources.S3Logs.Status' --output json

    matchers:
      - type: word
        words:
          - "DISABLED"

    extractors:
      - type: dsl
        dsl:
          - '"GuardDuty S3 Protection " + detector + " is Disabled"'
# digest: 490a004630440220387e0c5119e515ad2a417b55a14385fa7351bff2ebaa4573cbf2b5e8c477565402201cb8e0b93464b42fe2a406ab5f4482bd873a0315161f070c00f8cefd70f86b5e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-protection-disabled-guardduty-s3-protection-disabled.yaml`](../../pocs/2025/2025_s3-protection-disabled-guardduty-s3-protection-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/guardduty/s3-protection-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/scrt/sitecore-nuclei-exploit/blob/main/.new-additions
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-aws-compliance/controls/control.guardduty_detector_s3_protection_enabled
- https://docs.aws.amazon.com/guardduty/latest/ug/s3-protection.html
- https://github.com/projectdiscovery/nuclei-templates
- https://cyberalert.com.pl/articles/iam-audit-multicloud-shinyhunters-2026-en.html
- https://docs.aws.amazon.com/guardduty/latest/ug/disable-malware-s3-protected-bucket.html
- https://github.com/k-paulius/aws-security-baseline/blob/main/guardduty/scripts/README.md
- https://hub.powerpipe.io/mods/turbot/steampipe-mod-aws-compliance/queries/guardduty_detector_s3_protection_enabled
- https://docs.aws.amazon.com/guardduty/latest/ug/gdu-malware-protection-s3.html
