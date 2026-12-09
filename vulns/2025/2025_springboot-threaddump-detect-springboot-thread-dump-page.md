---
title: 'springboot-threaddump: Detect Springboot Thread Dump page'
cve: ''
severity: 低危
type: ''
vendor: ''
product: springboot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-threaddump.yaml
biupoc_url: https://poc.biu.life/ti/Xq8SVKVVOlivoJh2aYnQ51pgxZW13z_k7VnoXcHuxUO7QGKzp6SeBObHOsRlsBeRGO9wlb1av4VdQIoQMeAuQ6Zebou8
references:
- https://docs.spring.io/spring-boot/api/rest/actuator/threaddump.html
- https://github.com/PortSwigger/spring-boot-dump-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://portswigger.net/bappstore/a348d765704c42d39dc4a4bdfb439ff0
- https://github.com/kagkarlsson/threaddump-demo
---

# springboot-threaddump: Detect Springboot Thread Dump page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xq8SVKVVOlivoJh2aYnQ51pgxZW13z_k7VnoXcHuxUO7QGKzp6SeBObHOsRlsBeRGO9wlb1av4VdQIoQMeAuQ6Zebou8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：springboot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The threaddump endpoint provides a thread dump from the application's JVM.

## PoC

```yaml
id: springboot-threaddump

info:
  name: Detect Springboot Thread Dump page
  author: philippedelteil
  severity: low
  description: The threaddump endpoint provides a thread dump from the application's JVM.
  reference:
    - https://docs.spring.io/spring-boot/docs/2.4.11-SNAPSHOT/actuator-api/htmlsingle/#threaddump
  metadata:
    max-request: 2
  tags: springboot,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/threaddump"
      - "{{BaseURL}}/actuator/threaddump"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"threads":'
          - '"threadName":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "application/vnd.spring-boot.actuator"
          - "application/vnd.spring-boot.actuator.v2+json"
          - "application/vnd.spring-boot.actuator.v1+json"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d8424d177e59c14f3e0843d7f5bead3e67a9c097a8c6a0f34b0e154f0d166032022100db820cdac97c94d6f288539eb5ffaebf1fc42eacb29adba72fc5af15fc677b1a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_springboot-threaddump-detect-springboot-thread-dump-page.yaml`](../../pocs/2025/2025_springboot-threaddump-detect-springboot-thread-dump-page.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/springboot/springboot-threaddump.yaml
- https://docs.spring.io/spring-boot/api/rest/actuator/threaddump.html
- https://github.com/PortSwigger/spring-boot-dump-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://portswigger.net/bappstore/a348d765704c42d39dc4a4bdfb439ff0
- https://github.com/kagkarlsson/threaddump-demo
