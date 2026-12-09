---
title: 'wasabi-bucket-takeover: wasabi Bucket Takeover - Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: wasabi
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wasabi-bucket-takeover.yaml
biupoc_url: https://poc.biu.life/ti/He7jqUVn-OIjFbuTnUeEa27A5EdOkL-pxePD-CZ9YazBGMFFbfZ_sEOBfzFw8z2JEIDAyKYX2u9Jr4pQWLtgc6EjZTOYwg
references:
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/417
- https://osintteam.blog/wasabi-bucket-takeover-bug-bounty-7520e8decde7
- https://medium.com/@wonder9080/%EC%98%A4%EB%8A%98%EC%9D%98-%EC%B7%A8%EC%95%BD%EC%A0%90-%EC%97%B0%EA%B5%AC-week-1-day-5-fe763d483991
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/EdOverflow/can-i-take-over-xyz/discussions/449
---

# wasabi-bucket-takeover: wasabi Bucket Takeover - Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/He7jqUVn-OIjFbuTnUeEa27A5EdOkL-pxePD-CZ9YazBGMFFbfZ_sEOBfzFw8z2JEIDAyKYX2u9Jr4pQWLtgc6EjZTOYwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wasabi
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

wasabi Bucket takeover was detected.

## PoC

```yaml
id: wasabi-bucket-takeover

info:
  name: wasabi Bucket Takeover - Detection
  author: philippedelteil
  severity: high
  description: |
    wasabi Bucket takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/417
  metadata:
    verified: true
    max-request: 1
    shodan-query: "wasabis3"
  tags: takeover,wasabi,bucket,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip
          - contains(tolower(header), "wasabis3")
        condition: and

      - type: word
        words:
          - "The specified bucket does not exist"
          - "BucketName"
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '<li>BucketName: (.*?)</li>'
          - '<BucketName>(.*?)</BucketName>'
# digest: 490a004630440220772d7db9d7eabfc470d8fcf910bf7e2b5a63b21483ab56dd1254dfcdd8e1b206022035a36011c42b3d39357246677a372c8acc949b8b74aaf03030a628beddefeb07:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wasabi-bucket-takeover-wasabi-bucket-takeover-detection.yaml`](../../pocs/2025/2025_wasabi-bucket-takeover-wasabi-bucket-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wasabi-bucket-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/417
- https://osintteam.blog/wasabi-bucket-takeover-bug-bounty-7520e8decde7
- https://medium.com/@wonder9080/%EC%98%A4%EB%8A%98%EC%9D%98-%EC%B7%A8%EC%95%BD%EC%A0%90-%EC%97%B0%EA%B5%AC-week-1-day-5-fe763d483991
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/EdOverflow/can-i-take-over-xyz/discussions/449
