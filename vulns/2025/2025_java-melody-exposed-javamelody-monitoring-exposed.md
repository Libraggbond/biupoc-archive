---
title: 'java-melody-exposed: JavaMelody Monitoring Exposed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Java Melody
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/java-melody-exposed.yaml
biupoc_url: https://poc.biu.life/ti/XPQXoLv9mfhqOIvqYFpI71gwvLwkezJT1kecmfYOs22kp8Ja8bIyD0l4XREKD6NwcyCIZG8aMulmuQzzQwI0nIY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/java-melody-exposed.yaml
- https://github.com/javamelody/javamelody
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.0
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/projectdiscovery/nuclei/issues/6397
- https://github.com/javamelody/javamelody/wiki/UserGuideAdvanced
- https://www.baeldung.com/javamelody-runtime-statistics-monitoring
- https://github.com/fschlag/javamelody-prometheus-exporter
---

# java-melody-exposed: JavaMelody Monitoring Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XPQXoLv9mfhqOIvqYFpI71gwvLwkezJT1kecmfYOs22kp8Ja8bIyD0l4XREKD6NwcyCIZG8aMulmuQzzQwI0nIY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Java Melody
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JavaMelody is a tool used to monitor Java or Java EE applications in QA and production environments. JavaMelody was detected on this web application. One option in the dashboard is to "View http sessions". This can be used by an attacker to steal a user's session.

## PoC

```yaml
id: java-melody-exposed

info:
  name: JavaMelody Monitoring Exposed
  author: dhiyaneshDK,thomas_from_offensity
  severity: medium
  description: JavaMelody is a tool used to monitor Java or Java EE applications in QA and production environments. JavaMelody was detected on this web application. One option in the dashboard is to "View http sessions". This can be used by an attacker to steal a user's session.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/javamelody-publicly-accessible/
    - https://github.com/javamelody/javamelody/wiki/UserGuide#16-security
  metadata:
    max-request: 2
  tags: config,java,javamelody,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/monitoring'
      - '{{BaseURL}}/..%3B/monitoring'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Monitoring JavaMelody on'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022027051ca89a25a36852ac6a2075b7b44edd781a53126517942bbff69f77e6eb620221008e2e770448d0e3acf9806ff836bf9c2606a24a77e8882110d137e832acc84ae8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_java-melody-exposed-javamelody-monitoring-exposed.yaml`](../../pocs/2025/2025_java-melody-exposed-javamelody-monitoring-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/java-melody-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/java-melody-exposed.yaml
- https://github.com/javamelody/javamelody
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.1.0
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/projectdiscovery/nuclei/issues/6397
- https://github.com/javamelody/javamelody/wiki/UserGuideAdvanced
- https://www.baeldung.com/javamelody-runtime-statistics-monitoring
- https://github.com/fschlag/javamelody-prometheus-exporter
