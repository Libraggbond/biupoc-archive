---
title: 'express-stack-trace: Express Stack Trace'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Express Stack Trace
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/express-stack-trace.yaml
biupoc_url: https://poc.biu.life/ti/qPm6u_hrRPMJSnpOZ2j47aFymQ_q5mo7RlEAc8ln-si0NuiSqLg5vEQ7GLbURUab4MKPROwsQA
references:
- https://www.npmjs.com/package/stack-trace
- https://stackoverflow.com/questions/15508572/getting-the-stack-trace-in-a-custom-error-handler-in-express
- https://expressjs.com/en/guide/error-handling.html
- https://www.akto.io/test/express-stack-trace-enabled
- https://www.zaproxy.org/docs/alerts/200010-1/
- https://github.com/expressjs/express/issues/3920
- https://blog.appsignal.com/2025/07/16/express-for-node-error-handling-and-tracking-done-right.html
- https://medium.com/@mark.w.1987/handling-errors-in-express-a-beginners-guide-ff0019133758
---

# express-stack-trace: Express Stack Trace

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qPm6u_hrRPMJSnpOZ2j47aFymQ_q5mo7RlEAc8ln-si0NuiSqLg5vEQ7GLbURUab4MKPROwsQA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Express Stack Trace
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Express Stack trace is exposed.

## PoC

```yaml
id: express-stack-trace

info:
  name: Express Stack Trace
  author: DhiyaneshDk
  severity: low
  description: Express Stack trace is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Welcome to Express"
  tags: misconfig,express,intrusive,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/{{randstr}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "NotFoundError: Not Found"
          - "at Function.handle"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 404
# digest: 4b0a00483046022100cadb52e9d1f4202aa2bbc0bf65ae23afead90748aa8f686d8d6eeb92694ffc7c022100beefa6922b3bfff3a1ed9f301d2cd5f571bebf9fcd85d192c37e3e88c88d5e67:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_express-stack-trace-express-stack-trace.yaml`](../../pocs/2025/2025_express-stack-trace-express-stack-trace.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/express-stack-trace.yaml
- https://www.npmjs.com/package/stack-trace
- https://stackoverflow.com/questions/15508572/getting-the-stack-trace-in-a-custom-error-handler-in-express
- https://expressjs.com/en/guide/error-handling.html
- https://www.akto.io/test/express-stack-trace-enabled
- https://www.zaproxy.org/docs/alerts/200010-1/
- https://github.com/expressjs/express/issues/3920
- https://blog.appsignal.com/2025/07/16/express-for-node-error-handling-and-tracking-done-right.html
- https://medium.com/@mark.w.1987/handling-errors-in-express-a-beginners-guide-ff0019133758
