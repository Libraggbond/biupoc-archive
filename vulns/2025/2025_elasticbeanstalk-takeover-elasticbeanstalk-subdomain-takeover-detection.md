---
title: 'elasticbeanstalk-takeover: ElasticBeanstalk Subdomain Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ElasticBeanstalk Subdomain Takeover Detection
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/elasticbeanstalk-takeover.yaml
biupoc_url: https://poc.biu.life/ti/wZtdqQMhOp_6VPBygE5KJAi3nUVuCrGYWkr2YSo6snunsovcIfpE4Ra8B34PPcSJBHMZMMPojIziZrFR7Hf9OLUTAvoV68WNadC-s4aZtw8
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/elasticbeanstalk-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/147
- https://www.stratussecurity.com/post/aws-subdomain-takeover-guide
- https://diego95root.github.io/posts/STO-AWS/
- https://sahilojha.com.np/2023/08/01/elastic-beanstalk-subdomain-takeover/
- https://github.com/projectdiscovery/nuclei-templates/issues/8248
- https://csirt.divd.nl/cases/DIVD-2022-00007/
- https://domainprotect.cloud/test-records/cname-eb/
---

# elasticbeanstalk-takeover: ElasticBeanstalk Subdomain Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wZtdqQMhOp_6VPBygE5KJAi3nUVuCrGYWkr2YSo6snunsovcIfpE4Ra8B34PPcSJBHMZMMPojIziZrFR7Hf9OLUTAvoV68WNadC-s4aZtw8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ElasticBeanstalk Subdomain Takeover Detection
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ElasticBeanstalk subdomain takeover detected. A subdomain takeover occurs when an attacker gains control over a subdomain of a target domain. Typically, this happens when the subdomain has a canonical name (CNAME) in the Domain Name System (DNS), but no host is providing content for it.

## PoC

```yaml
id: elasticbeanstalk-takeover

info:
  name: ElasticBeanstalk Subdomain Takeover Detection
  author: philippedelteil,rotemreiss,zy9ard3,joaonevess
  severity: high
  description: ElasticBeanstalk subdomain takeover detected. A subdomain takeover occurs when an attacker gains control over a subdomain of a target domain. Typically, this happens when the subdomain has a canonical name (CNAME) in the Domain Name System (DNS), but no host is providing content for it.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/147
    - https://twitter.com/payloadartist/status/1362035009863880711
    - https://www.youtube.com/watch?v=srKIqhj_ki8
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-404
  metadata:
    max-request: 1
    comments: |
      Only CNAMEs with region specification are hijackable.
      You need to claim the CNAME in AWS portal (https://aws.amazon.com/) or via AWS CLI to confirm the takeover.
      Do not report this without claiming the CNAME.
      CLI command to verify the availability of the environment:
      aws elasticbeanstalk check-dns-availability --region {AWS_REGION} --cname-prefix {CNAME_PREFIX}
      For example:
      CNAME - 2rs3c.eu-west-1.elasticbeanstalk.com
      Command - aws elasticbeanstalk check-dns-availability --region eu-west-1 --cname-prefix 2rs3c
  tags: dns,takeover,aws,elasticbeanstalk,discovery

dns:
  - name: "{{FQDN}}"
    type: A

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - CNAME\t[a-z0-9_-]*\.(us|af|ap|ca|eu|me|sa|il)\-(north|east|west|south|northeast|southeast|central)\-[1-9]+\.elasticbeanstalk\.com

      - type: word
        words:
          - NXDOMAIN

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a004630440220343f1d9261aeccc083e747b8a83df76b1025c98a3d50daf3ae4252fca3a5329a02207b581fe6669e39398a13f291ce0172c222f54514e1063ca9bc73bcd36a893a02:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elasticbeanstalk-takeover-elasticbeanstalk-subdomain-takeover-detection.yaml`](../../pocs/2025/2025_elasticbeanstalk-takeover-elasticbeanstalk-subdomain-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/elasticbeanstalk-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/147
- https://www.stratussecurity.com/post/aws-subdomain-takeover-guide
- https://diego95root.github.io/posts/STO-AWS/
- https://sahilojha.com.np/2023/08/01/elastic-beanstalk-subdomain-takeover/
- https://github.com/projectdiscovery/nuclei-templates/issues/8248
- https://csirt.divd.nl/cases/DIVD-2022-00007/
- https://domainprotect.cloud/test-records/cname-eb/
