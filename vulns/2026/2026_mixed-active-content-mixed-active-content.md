---
title: 'mixed-active-content: Mixed Active Content'
cve: ''
severity: 低危
type: ''
vendor: ''
product: mixed-active-content
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mixed-active-content.yaml
biupoc_url: https://poc.biu.life/ti/0A3QVkjRfJ1UcwEIjDSEXWD76W31l0ZchtZpcfmtrkZZIYud8gVnFU2n9368LGzgZeVYMmavElo
references: []
---

# mixed-active-content: Mixed Active Content

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0A3QVkjRfJ1UcwEIjDSEXWD76W31l0ZchtZpcfmtrkZZIYud8gVnFU2n9368LGzgZeVYMmavElo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：mixed-active-content
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

This check detects if there are any active content loaded over HTTP instead of HTTPS.

## PoC

```yaml
id: mixed-active-content

info:
  name: Mixed Active Content
  author: Liwermor
  severity: low
  description: |
    This check detects if there are any active content loaded over HTTP instead of HTTPS.
  reference:
    - https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content
    - https://portswigger.net/kb/issues/01000400_mixed-content
    - https://resources.infosecinstitute.com/topics/vulnerabilities/https-mixed-content-vulnerability/
    - https://docs.gitlab.com/ee/user/application_security/dast/checks/319.1.html
  metadata:
    max-request: 1
  tags: misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    max-redirects: 0
    matchers:
      - type: regex
        part: body
        negative: true
        regex:
          - "(?mi)<!--\\[if (lt|lte) IE [0-9]*\\]>\\s*<script[^>]*\\ssrc=\"http://"

      - type: regex
        part: body
        negative: true
        regex:
          - "<!--\\s*<script"

      - type: regex
        part: body
        regex:
          - "<script[^>]*src=['\"]http://[^'\">]+['\"]"
          - "<iframe[^>]*src=['\"]http://[^'\">]+['\"]"
          - "<object[^>]*data=['\"]http://[^'\">]+['\"]"

      - type: dsl
        dsl:
          - 'startswith(tostring(BaseURL), "https://")'

    extractors:
      - type: regex
        group: 1
        part: body
        regex:
          - "<script[^>]*src=['\"](http[^s'\">][^'\">]*)['\"]"
          - "<iframe[^>]*src=['\"](http[^s'\">][^'\">]*)['\"]"
          - "<object[^>]*data=['\"](http[^s'\">][^'\">]*)['\"]"
# digest: 4b0a00483046022100e8e09dd785b1db0025a996fe261ca83383e6ed8262af4c00ee207bfa0320c1c102210096ef3a7e5f5c13df26f4ab4b117d301dc7e01e25fa2a67bb181db2c6db94e75e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mixed-active-content-mixed-active-content.yaml`](../../pocs/2026/2026_mixed-active-content-mixed-active-content.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mixed-active-content.yaml
- 无
