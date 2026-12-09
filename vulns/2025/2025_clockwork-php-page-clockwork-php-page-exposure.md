---
title: 'clockwork-php-page: Clockwork PHP page exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: clockwork-php-page
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/clockwork-php-page.yaml
biupoc_url: https://poc.biu.life/ti/-aiAvP_DkN0JdtASAdSLXIjSk7H3yfJs0jq0OAOUUmmDuOIh1yjeSmtybRr8ZTXTRqs_b5-qkhi3tkPZJI8
references:
- https://beaglesecurity.com/blog/vulnerability/clockwork-php-page-exposure.html
- https://s4e.io/tools/clockwork-php-page-exposure
- https://0vulns.medium.com/a-deep-dive-into-a-critical-vulnerability-in-clockwork-f68ddb5ec48c
- https://github.com/itsgoingd/clockwork
- https://www.acunetix.com/vulnerabilities/web/clockwork-php-dev-tool-enabled/
- https://www.invicti.com/web-application-vulnerabilities/clockwork-php-dev-tool-enabled
- https://underground.works/clockwork/
- https://github.com/1in9e/my-nuclei-templates/blob/main/clockwork-php-page.yml
---

# clockwork-php-page: Clockwork PHP page exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-aiAvP_DkN0JdtASAdSLXIjSk7H3yfJs0jq0OAOUUmmDuOIh1yjeSmtybRr8ZTXTRqs_b5-qkhi3tkPZJI8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：clockwork-php-page
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Clockwork php page was exposed, which allows admins to profile and debug the application, view database queries, HTTP requests, and other details right from the browser's developer tools.

## PoC

```yaml
id: clockwork-php-page

info:
  name: Clockwork PHP page exposure
  author: organiccrap
  severity: high
  description: |
    Clockwork php page was exposed, which allows admins to profile and debug the application, view database queries, HTTP requests, and other details right from the browser's developer tools.
  reference:
    - https://twitter.com/damian_89_/status/1250721398747791360
  metadata:
    max-request: 1
  tags: tech,clockwork,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/__clockwork/app'

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - <title>Clockwork</title>
          - <html ng-app="Clockwork" ng-csp="">
        part: body
        condition: or
# digest: 490a00463044022015136a19ce5c4460dd4386b14c9e7997f765f39761cdbcc899a00ffaed31ac5a02202b0941cb5b13b01c3af3b86c885c290aaf78c16da90dde845a1774ab1a0d7b95:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_clockwork-php-page-clockwork-php-page-exposure.yaml`](../../pocs/2025/2025_clockwork-php-page-clockwork-php-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/clockwork-php-page.yaml
- https://beaglesecurity.com/blog/vulnerability/clockwork-php-page-exposure.html
- https://s4e.io/tools/clockwork-php-page-exposure
- https://0vulns.medium.com/a-deep-dive-into-a-critical-vulnerability-in-clockwork-f68ddb5ec48c
- https://github.com/itsgoingd/clockwork
- https://www.acunetix.com/vulnerabilities/web/clockwork-php-dev-tool-enabled/
- https://www.invicti.com/web-application-vulnerabilities/clockwork-php-dev-tool-enabled
- https://underground.works/clockwork/
- https://github.com/1in9e/my-nuclei-templates/blob/main/clockwork-php-page.yml
