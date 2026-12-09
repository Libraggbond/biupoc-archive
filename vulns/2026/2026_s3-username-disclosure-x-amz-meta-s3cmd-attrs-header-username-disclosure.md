---
title: 's3-username-disclosure: x-amz-meta-s3cmd-attrs Header Username Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: s3
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/s3-username-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/nmjOV0oTZjg15Lg8XO3YdWMAHb00vxFUKgwYfbCTI4jukb_6THQFRzzrKK3ZZ5Rjp5DmmG6B2L7xxw7MZSnsb6QIkJPQQYYrHNrypQ_r6mT1WIqoDA
references:
- https://pentest-tools.com/vulnerabilities-exploits/x-amz-meta-s3cmd-attrs-header-username-disclosure_28687
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/s3-username-disclosure.yaml
- https://hackerone.com/reports/262649
- https://arbazhussain.medium.com/username-disclose-at-s3-balsamiq-d98336d4012d
- https://github.com/s3tools/s3cmd/issues/67
- https://hackerone.com/reports/173175
- https://hackerone.com/reports/667032
- https://hackerone.com/reports/374907
- https://medium.com/@ronithomas10/security-misconfiguration-amazon-s3-server-06eee3825152
---

# s3-username-disclosure: x-amz-meta-s3cmd-attrs Header Username Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nmjOV0oTZjg15Lg8XO3YdWMAHb00vxFUKgwYfbCTI4jukb_6THQFRzzrKK3ZZ5Rjp5DmmG6B2L7xxw7MZSnsb6QIkJPQQYYrHNrypQ_r6mT1WIqoDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：s3
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposure of the x-amz-meta-s3cmd-attrs header in S3 objects, which can disclose sensitive information including the username (uname), user ID (uid), group name (gname), and group ID (gid) of the user who uploaded the file using s3cmd.

## PoC

```yaml
id: s3-username-disclosure

info:
  name: x-amz-meta-s3cmd-attrs Header Username Disclosure
  author: DhiyaneshDK
  severity: low
  description: |
    Detected exposure of the x-amz-meta-s3cmd-attrs header in S3 objects, which can disclose sensitive information including the username (uname), user ID (uid), group name (gname), and group ID (gid) of the user who uploaded the file using s3cmd.
  remediation: |
    Use s3cmd with --no-preserve flag or set preserve_attrs = False in s3cmd configuration to prevent storing filesystem attributes in S3 object metadata.
  reference:
    - https://github.com/s3tools/s3cmd/issues/1173
    - https://hackerone.com/reports/819146
    - https://medium.com/@jonathanbouman/how-s3cmd-discloses-your-linux-username-to-the-world-b9e4d79cb9e3
  metadata:
    max-request: 1
    shodan-query: 'x-amz-meta-s3cmd-attrs'
  tags: s3,aws,exposure,misconfig,header,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: regex
        part: header
        regex:
          - (?mi)^x-amz-meta-s3cmd-attrs:\s*\S.+$

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: header
        regex:
          - (?mi)^(x-amz-meta-s3cmd-attrs:\s*\S.+)$
# digest: 4a0a004730450221009002efafa6d4eb46cc06873ed7273151352791f1731abbcb2a949e2cbd6f384d02206da1fb01dcdbfdb1ca635876e013aedf1dc9661e43c7f04bebe6b0733fa0e937:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_s3-username-disclosure-x-amz-meta-s3cmd-attrs-header-username-disclosure.yaml`](../../pocs/2026/2026_s3-username-disclosure-x-amz-meta-s3cmd-attrs-header-username-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/x-amz-meta-s3cmd-attrs-header-username-disclosure_28687
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/s3-username-disclosure.yaml
- https://hackerone.com/reports/262649
- https://arbazhussain.medium.com/username-disclose-at-s3-balsamiq-d98336d4012d
- https://github.com/s3tools/s3cmd/issues/67
- https://hackerone.com/reports/173175
- https://hackerone.com/reports/667032
- https://hackerone.com/reports/374907
- https://medium.com/@ronithomas10/security-misconfiguration-amazon-s3-server-06eee3825152
