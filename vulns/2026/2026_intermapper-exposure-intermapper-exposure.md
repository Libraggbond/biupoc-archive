---
title: 'intermapper-exposure: InterMapper - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: intermapper
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/intermapper-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-kk45YICEq7kwluK0eg9RQhTE8aoWm28bW6VMszbrWPQk5Qhgx21JeUR0urIrHw8COvR3PafUSlY
references:
- https://pentest-tools.com/vulnerabilities-exploits/intermapper-exposure_28627
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/04d1bf690ed723bba93070e74d922a9587f59e34
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/intermapper-exposure.yaml
---

# intermapper-exposure: InterMapper - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-kk45YICEq7kwluK0eg9RQhTE8aoWm28bW6VMszbrWPQk5Qhgx21JeUR0urIrHw8COvR3PafUSlY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：intermapper
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected unauthenticated InterMapper access, which could allow unauthorized users to view or interact with monitoring data without proper authentication.

## PoC

```yaml
id: intermapper-exposure

info:
  name: InterMapper - Exposure
  author: pussycat0x
  severity: high
  description: |
    Detected unauthenticated InterMapper access, which could allow unauthorized users to view or interact with monitoring data without proper authentication.
  metadata:
    max-request: 1
    verified: true
    shodan-query: html:"InterMapper"
  tags: exposure,intermapper,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 2
    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body, 'Device List','Outages','Full','Statistics','InterMapper Server')"
        condition: and
# digest: 4a0a00473045022045f0f2b20b3a4b178d7c945ab7e2cbd22f901dcda5822c6971d602b5dd5ea16b022100953399b01df6df87cc419b81aea23ae41f21d96a496747419b708f6ee7b95cb7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_intermapper-exposure-intermapper-exposure.yaml`](../../pocs/2026/2026_intermapper-exposure-intermapper-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/intermapper-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/intermapper-exposure_28627
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/04d1bf690ed723bba93070e74d922a9587f59e34
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/intermapper-exposure.yaml
