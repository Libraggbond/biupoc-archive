---
title: 'selenium-grid-exposure: Selenium Grid Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Selenium Grid
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/selenium-grid-exposure.yaml
biupoc_url: https://poc.biu.life/ti/zWKna5abTzGkNpefWHrIkIPQMXiAnXzrVJ4234w5vsOhvJcKYN5lR0i2-O4bZAo92OG0OBqx--eVWQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/selenium-grid-exposure_28602
- https://www.wiz.io/blog/seleniumgreed-cryptomining-exploit-attack-flow-remediation-steps
- https://thehackernews.com/2024/09/exposed-selenium-grid-servers-targeted.html
- https://foresiet.com/blog/selenium-grid-exploit-proxyjacking-cryptomining/
- https://thehackernews.com/2024/07/ongoing-cyberattack-targets-exposed.html
- https://github.com/projectdiscovery/nuclei-templates/issues/4455
- https://www.ministryoftesting.com/articles/selenium-greed-ongoing-cyber-attack-targets-exposed-selenium-grid-services
- https://threats.wiz.io/all-incidents/seleniumgreed-threat-actors-exploit-exposed-selenium-grid-services-for-cryptomining
- https://www.selenium.dev/documentation/grid/
---

# selenium-grid-exposure: Selenium Grid Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zWKna5abTzGkNpefWHrIkIPQMXiAnXzrVJ4234w5vsOhvJcKYN5lR0i2-O4bZAo92OG0OBqx--eVWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Selenium Grid
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected Selenium Grid console without authentication, exposing internal network IPs, container names, OS details, software versions, and browser node configurations. Attackers could abuse this for SSRF, internal reconnaissance, or resource hijacking.

## PoC

```yaml
id: selenium-grid-exposure

info:
  name: Selenium Grid Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected Selenium Grid console without authentication, exposing internal network IPs, container names, OS details, software versions, and browser node configurations. Attackers could abuse this for SSRF, internal reconnaissance, or resource hijacking.
  reference:
    - https://www.selenium.dev/documentation/grid/
    - https://github.com/SeleniumHQ/selenium
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"Selenium Grid" "ready"
    fofa-query: body="Selenium Grid" && body="ready"
  tags: selenium,grid,testing,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wd/hub/status"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "\"value\"", "\"ready\"", "\"message\"", "Selenium Grid ready")'
          - 'contains_any(body, "\"browserName\"", "\"slots\"", "\"availability\"")'
        condition: and
# digest: 4b0a00483046022100899184585bf266fc3d21c9be352edefe3e6715e16017ea368e1d81484191f8ce022100b8b90b5ec2c569d402c5d43ddb24c0eaf22d56b8394d9b9330caeb5136d1f646:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_selenium-grid-exposure-selenium-grid-exposure.yaml`](../../pocs/2026/2026_selenium-grid-exposure-selenium-grid-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/selenium-grid-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/selenium-grid-exposure_28602
- https://www.wiz.io/blog/seleniumgreed-cryptomining-exploit-attack-flow-remediation-steps
- https://thehackernews.com/2024/09/exposed-selenium-grid-servers-targeted.html
- https://foresiet.com/blog/selenium-grid-exploit-proxyjacking-cryptomining/
- https://thehackernews.com/2024/07/ongoing-cyberattack-targets-exposed.html
- https://github.com/projectdiscovery/nuclei-templates/issues/4455
- https://www.ministryoftesting.com/articles/selenium-greed-ongoing-cyber-attack-targets-exposed-selenium-grid-services
- https://threats.wiz.io/all-incidents/seleniumgreed-threat-actors-exploit-exposed-selenium-grid-services-for-cryptomining
- https://www.selenium.dev/documentation/grid/
