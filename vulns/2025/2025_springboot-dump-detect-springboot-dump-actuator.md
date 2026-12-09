---
title: 'springboot-dump: Detect Springboot Dump Actuator'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot dump
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-dump.yaml
biupoc_url: https://poc.biu.life/ti/3lG0hCQGZA6CtleIjNCryQAnn5MRCCSMtWrMpIrLEkIQ7RQ2ZuW6DNNJ4Ln0cBuroqg0Zq9fHi4tfOnMRCRe
references:
- https://portswigger.net/bappstore/a348d765704c42d39dc4a4bdfb439ff0
- https://docs.spring.io/spring-boot/api/rest/actuator/heapdump.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/springboot/springboot-dump.yaml
- https://cametom006.medium.com/how-i-found-and-bypassed-a-spring-boot-actuator-information-disclosure-bug-c4930b740a50
---

# springboot-dump: Detect Springboot Dump Actuator

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3lG0hCQGZA6CtleIjNCryQAnn5MRCCSMtWrMpIrLEkIQ7RQ2ZuW6DNNJ4Ln0cBuroqg0Zq9fHi4tfOnMRCRe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot dump
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Performs a thread dump

## PoC

```yaml
id: springboot-dump

info:
  name: Detect Springboot Dump Actuator
  author: pussycat0x
  severity: low
  description: Performs a thread dump
  metadata:
    max-request: 2
  tags: springboot,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/dump"
      - "{{BaseURL}}/actuator/dump"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "threadName"
          - "threadId"
          - "waitedTime"
          - "lockName"
          - "stackTrace"
          - "methodName"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100897d2df35130ed4cc6eae48b12e5713c229d82edcc50c708977119ab7d159da502206d40195e6c9f5dbefa61990d0e17fd5a2651f2b2af6a077df26400443e7ddc86:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-dump-detect-springboot-dump-actuator.yaml`](../../pocs/2025/2025_springboot-dump-detect-springboot-dump-actuator.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-dump.yaml
- https://portswigger.net/bappstore/a348d765704c42d39dc4a4bdfb439ff0
- https://docs.spring.io/spring-boot/api/rest/actuator/heapdump.html
- https://www.wiz.io/blog/spring-boot-actuator-misconfigurations
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/springboot/springboot-dump.yaml
- https://cametom006.medium.com/how-i-found-and-bypassed-a-spring-boot-actuator-information-disclosure-bug-c4930b740a50
