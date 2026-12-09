---
title: 'javamelody-detect: JavaMelody Monitoring Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: JavaMelody
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/javamelody-detect.yaml
biupoc_url: https://poc.biu.life/ti/aMCJRwakiB44zE0cHpDCgg2WOian3MDY6WD5XameogPhZPlTHLkvHE1IYUFL9-P35TwMyHM4d5SlASwIK44o53QwBA
references:
- https://s4e.io/tools/exposed-javamelody-monitoring-scanner
- https://www.acunetix.com/vulnerabilities/web/javamelody-publicly-accessible/
- https://github.com/javamelody/javamelody/wiki/UserGuide
- https://www.baeldung.com/javamelody-runtime-statistics-monitoring
- https://github.com/javamelody/javamelody/wiki/UserGuideAdvanced
- https://www.ddosi.org/afrog/
- https://www.scribd.com/document/750003702/nykaa
---

# javamelody-detect: JavaMelody Monitoring Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aMCJRwakiB44zE0cHpDCgg2WOian3MDY6WD5XameogPhZPlTHLkvHE1IYUFL9-P35TwMyHM4d5SlASwIK44o53QwBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：JavaMelody
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JavaMelody is a tool used to monitor Java or Java EE applications in QA and production environments. JavaMelody was detected on this web application. One option in the dashboard is to "View http sessions".This can be used by an attacker to steal a user's session.fofa: app="JavaMelody"

## PoC

```yaml
id: javamelody-detect

info:
  name: JavaMelody Monitoring Exposed
  author: zan8in
  severity: high
  verified: true
  description: |-
    JavaMelody is a tool used to monitor Java or Java EE applications in QA and production environments. JavaMelody was detected on this web application. One option in the dashboard is to "View http sessions".
    This can be used by an attacker to steal a user's session.
    fofa: app="JavaMelody"
  reference:
    - https://www.acunetix.com/vulnerabilities/web/javamelody-publicly-accessible/
    - https://github.com/javamelody/javamelody/wiki/UserGuide#16-security
    - https://mp.weixin.qq.com/s/ye9qWPm0wcn90zoKQpExGg
    - https://paper.seebug.org/705/
  tags: javamelody,monitoring,exposed,security,default,admin,credentials
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /monitoring
    expression: response.status == 200 && response.body.bcontains(b'Monitoring JavaMelody on')
  r1:
    request:
      method: GET
      path: /..%3B/monitoring
    expression: response.status == 200 && response.body.bcontains(b'Monitoring JavaMelody on')
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_javamelody-detect-javamelody-monitoring-exposed.yaml`](../../pocs/2025/2025_javamelody-detect-javamelody-monitoring-exposed.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/javamelody-detect.yaml
- https://s4e.io/tools/exposed-javamelody-monitoring-scanner
- https://www.acunetix.com/vulnerabilities/web/javamelody-publicly-accessible/
- https://github.com/javamelody/javamelody/wiki/UserGuide
- https://www.baeldung.com/javamelody-runtime-statistics-monitoring
- https://github.com/javamelody/javamelody/wiki/UserGuideAdvanced
- https://www.ddosi.org/afrog/
- https://www.scribd.com/document/750003702/nykaa
