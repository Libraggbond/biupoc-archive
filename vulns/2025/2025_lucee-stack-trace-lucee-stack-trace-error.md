---
title: 'lucee-stack-trace: Lucee Stack Trace Error'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Lucee
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/lucee-stack-trace.yaml
biupoc_url: https://poc.biu.life/ti/lrbYGjKYeAl_nErCW9VQ51psOt7rpk4Sqq3oRnkisFP3i0B8l9ppp_iI7E98jp2zKcufkdJlT5ETwnY
references:
- https://www.acunetix.com/vulnerabilities/web/lucee-stacktrace-information-disclosure/
- https://dev.lucee.org/t/5-3-10-http-call-errors/12281
- https://stackoverflow.com/questions/44529480/lucee-not-showing-run-time-errors
- https://docs.lucee.org/recipes/troubleshooting.html
- https://dev.lucee.org/t/how-do-i-enable-robust-exception-information-error-we-re-sorry-an-error-occurred/12212
- https://docs.lucee.org/categories/debugging.html
- https://www.petefreitag.com/blog/read-coldfusion-stacktrace/
- https://docs.lucee.org/reference/tags/throw.html
- https://dev.lucee.org/t/cfspreadsheet-cfc-error-after-upgrade-6-0-0-585/13132
- https://download.lucee.org/changelog/?version=6.0
---

# lucee-stack-trace: Lucee Stack Trace Error

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lrbYGjKYeAl_nErCW9VQ51psOt7rpk4Sqq3oRnkisFP3i0B8l9ppp_iI7E98jp2zKcufkdJlT5ETwnY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Lucee
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Lucee Stack Trace error exposed.

## PoC

```yaml
id: lucee-stack-trace

info:
  name: Lucee Stack Trace Error
  author: dhiyaneshDK
  severity: low
  description: Lucee Stack Trace error exposed.
  metadata:
    max-request: 1
    shodan-query: http.title:"Lucee"
  tags: lucee,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'lucee.runtime'

      - type: status
        status:
          - 500
          - 200
        condition: or
# digest: 4b0a00483046022100eade2158340d3b2c153280982b96bc2b833e4161b35c0251cd38d044075ac1240221008796addb7c32e041244e061346421e51ae1fc3beafc90483e654e1a26b82fc5c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lucee-stack-trace-lucee-stack-trace-error.yaml`](../../pocs/2025/2025_lucee-stack-trace-lucee-stack-trace-error.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/lucee-stack-trace.yaml
- https://www.acunetix.com/vulnerabilities/web/lucee-stacktrace-information-disclosure/
- https://dev.lucee.org/t/5-3-10-http-call-errors/12281
- https://stackoverflow.com/questions/44529480/lucee-not-showing-run-time-errors
- https://docs.lucee.org/recipes/troubleshooting.html
- https://dev.lucee.org/t/how-do-i-enable-robust-exception-information-error-we-re-sorry-an-error-occurred/12212
- https://docs.lucee.org/categories/debugging.html
- https://www.petefreitag.com/blog/read-coldfusion-stacktrace/
- https://docs.lucee.org/reference/tags/throw.html
- https://dev.lucee.org/t/cfspreadsheet-cfc-error-after-upgrade-6-0-0-585/13132
- https://download.lucee.org/changelog/?version=6.0
