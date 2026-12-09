---
title: 'x-backend-server-header-detect: X-Backend-Server Header - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: x-backend-server-header-detect
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/x-backend-server-header-detect.yaml
biupoc_url: https://poc.biu.life/ti/VnstioXXyOZ9fqpW7aZwVgUAAroUXfOonyXPeusj10LptA-D_Ar6kdWgz1WdiFBbfTiKwRw4tU2wnSC0mOJEdvzHl0QbFB26ygOsMmk
references:
- https://pentest-tools.com/vulnerabilities-exploits/x-backend-server-header-exposure_28265
- https://docs.gitlab.com/user/application_security/dast/browser/checks/16.4/
- https://www.zaproxy.org/docs/alerts/10039/
- https://docs.stackhawk.com/vulnerabilities/10039/
- https://s4e.io/tools/x-backend-server-header-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/8a548e7f602714913a06deb964971af474f808cc
---

# x-backend-server-header-detect: X-Backend-Server Header - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VnstioXXyOZ9fqpW7aZwVgUAAroUXfOonyXPeusj10LptA-D_Ar6kdWgz1WdiFBbfTiKwRw4tU2wnSC0mOJEdvzHl0QbFB26ygOsMmk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：x-backend-server-header-detect
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Detected that the website returned the X-Backend-Server header, which included potentially internal or hidden IP addresses or hostnames. By exposing these values, attackers might have attempted to circumvent security proxies and access these hosts directly.

## PoC

```yaml
id: x-backend-server-header-detect

info:
  name: X-Backend-Server Header - Exposure
  author: pussycat0x
  severity: low
  description: |
    Detected that the website returned the X-Backend-Server header, which included potentially internal or hidden IP addresses or hostnames. By exposing these values, attackers might have attempted to circumvent security proxies and access these hosts directly.
  remediation: disable revealing the X-Backend-Server header value.
  reference:
    - https://docs.gitlab.com/user/application_security/dast/browser/checks/16.4/
    - https://www.zaproxy.org/docs/alerts/10039/
  metadata:
    verified: true
    max-request: 1
    shodan-query: "X-Backend-Server"
  tags: headers,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/en"

    matchers:
      - type: word
        part: header
        words:
          - "X-Backend-Server"

    extractors:
      - type: regex
        part: header
        name: hostname
        group: 1
        regex:
          - 'X-Backend-Server: ([A-Za-z0-9.-]+)'
# digest: 4a0a0047304502210085aec261623a4c7c8cbb73cf739b3f9ff1d25058783dfdfae146b9c7583bd477022024c10e372b8a588b56c142d5ec09901fab83c30165d33f17c019e40c19f96b82:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_x-backend-server-header-detect-x-backend-server-header-exposure.yaml`](../../pocs/2025/2025_x-backend-server-header-detect-x-backend-server-header-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/x-backend-server-header-detect.yaml
- https://pentest-tools.com/vulnerabilities-exploits/x-backend-server-header-exposure_28265
- https://docs.gitlab.com/user/application_security/dast/browser/checks/16.4/
- https://www.zaproxy.org/docs/alerts/10039/
- https://docs.stackhawk.com/vulnerabilities/10039/
- https://s4e.io/tools/x-backend-server-header-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/8a548e7f602714913a06deb964971af474f808cc
