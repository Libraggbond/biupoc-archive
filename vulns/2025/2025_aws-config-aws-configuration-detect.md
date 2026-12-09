---
title: 'aws-config: AWS Configuration - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: aws-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/aws-config.yaml
biupoc_url: https://poc.biu.life/ti/-zav1znWuj5HGdJYUdHhPjq7yfaY4BCXW0VuEer-fyBlRdbDNmZbSQAdrgx9Q_G0ZvETaV1GoVKiQQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/aws/aws-detect.yaml
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://docs.aws.amazon.com/config/latest/developerguide/how-does-config-work.html
- https://aws.amazon.com/config/
- https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config.html
- https://github.com/projectdiscovery/nuclei-templates
---

# aws-config: AWS Configuration - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-zav1znWuj5HGdJYUdHhPjq7yfaY4BCXW0VuEer-fyBlRdbDNmZbSQAdrgx9Q_G0ZvETaV1GoVKiQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：aws-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

AWS config found via /.aws/config.

## PoC

```yaml
id: aws-config

info:
  name: AWS Configuration - Detect
  author: m4lwhere
  severity: medium
  description: AWS config found via /.aws/config.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: config,exposure,aws,credential,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.aws/config"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - 'aws_access_key_id\s*=\s*'
          - 'region\s*=\s*'

      - type: word
        part: body
        words:
          - '[default]'

      - type: status
        status:
          - 200
# digest: 490a00463044022027be8d7c9ba7e7ea81d6cff5ff3f0adc2e19946dd942553a8fb6a17d80a67c0b022056f7ed86a15236ccb45d3e3ed2377371ced0112092bb37b05c4177a92abcd687:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aws-config-aws-configuration-detect.yaml`](../../pocs/2025/2025_aws-config-aws-configuration-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/aws-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/aws/aws-detect.yaml
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://docs.aws.amazon.com/config/latest/developerguide/how-does-config-work.html
- https://aws.amazon.com/config/
- https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config.html
- https://github.com/projectdiscovery/nuclei-templates
