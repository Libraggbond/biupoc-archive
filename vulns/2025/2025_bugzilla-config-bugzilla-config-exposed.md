---
title: 'bugzilla-config: Bugzilla - Config Exposed'
cve: ''
severity: 低危
type: ''
vendor: mozilla
product: Bugzilla
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/bugzilla-config.yaml
biupoc_url: https://poc.biu.life/ti/oEyFGn9R5OOIqKWSn1D775A5jVEC0Xmf2flzQNxR0TSlTDLR8m6AnOdwftwVd_BffTrLGX_OOuGH
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/bugzilla-config.yaml
- https://s4e.io/tools/bugzilla-config-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/17022689225
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
---

# bugzilla-config: Bugzilla - Config Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oEyFGn9R5OOIqKWSn1D775A5jVEC0Xmf2flzQNxR0TSlTDLR8m6AnOdwftwVd_BffTrLGX_OOuGH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Bugzilla
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Because the config.cgi is publicly exposed, it is possible to enumerate main domain and possible users registered on Bugzilla server.

## PoC

```yaml
id: bugzilla-config

info:
  name: Bugzilla - Config Exposed
  author: icarot
  severity: low
  description: |
    Because the config.cgi is publicly exposed, it is possible to enumerate main domain and possible users registered on Bugzilla server.
  reference:
    - https://github.com/bugzilla/bugzilla/
  classification:
    cpe: cpe:2.3:a:mozilla:bugzilla:-:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: mozilla
    product: bugzilla
    shodan-query: title:"Bugzilla"
  tags: bugzilla,mozilla,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.cgi"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "base_url", "maintainer")'
          - 'contains(content_type, "application/x-javascript")'
        condition: and

    extractors:
      - type: regex
        name: base_url
        group: 1
        part: body
        regex:
          - ".+base_url.+:.(?<base_url>\\'.+\\')"

      - type: regex
        name: maintainer
        group: 1
        part: body
        regex:
          - ".+maintainer.+:.(?<maintainer>\\'.+\\')"
# digest: 4a0a00473045022078a836d8f65f5e24b8ec5847d82d3608817277d2f5b022e9c0f8820452da051b022100865984c47a9b161e2da0bf029397427051e1d1185b4e9e2320f1d53e9091a168:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bugzilla-config-bugzilla-config-exposed.yaml`](../../pocs/2025/2025_bugzilla-config-bugzilla-config-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/bugzilla-config.yaml
- https://s4e.io/tools/bugzilla-config-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/17022689225
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.8
