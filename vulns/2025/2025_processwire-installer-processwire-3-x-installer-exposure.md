---
title: 'processwire-installer: ProcessWire 3.x Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: processwire
product: ProcessWire
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/processwire-installer.yaml
biupoc_url: https://poc.biu.life/ti/TfRECIAG3wZNZAVksOlwAZveGLJ9f1pMe213h6kIdA9hFeCYTZSnNrjlgXQH9AtW8RPZIvx-Jo4MpYThP_do9Aa6nCfR
references:
- https://www.scribd.com/document/750003702/nykaa
- https://processwire.com/talk/topic/26286-new-website-loads-processwire-3x-installer-page-instead-of-home-page/
- https://processwire.com/docs/start/install/new/
- https://processwire.com/docs/start/install/upgrade/from-3.x/
- https://github.com/processwire/processwire/
- https://processwire.com/docs/start/install/troubleshooting/
- https://www.deployhq.com/guides/processwire
- https://processwire.com/talk/topic/29541-cve-2023-24676/
---

# processwire-installer: ProcessWire 3.x Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TfRECIAG3wZNZAVksOlwAZveGLJ9f1pMe213h6kIdA9hFeCYTZSnNrjlgXQH9AtW8RPZIvx-Jo4MpYThP_do9Aa6nCfR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ProcessWire
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ProcessWire 3.x is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: processwire-installer

info:
  name: ProcessWire 3.x Installer Exposure
  author: pussycat0x
  severity: high
  description: ProcessWire 3.x is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:processwire:processwire:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: processwire
    product: processwire
    shodan-query: title:"ProcessWire 3.x Installer"
  tags: misconfig,processwire,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/install.php'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>ProcessWire 3.x Installer'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203d8b79254cab63ab6f66d606f20af0e841be642deb9da9c623e502a628f6f01e022100983f8d65dfa1d9c3cd3c110477663300e023370a4c6e02f35f426dcb1b77621a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_processwire-installer-processwire-3-x-installer-exposure.yaml`](../../pocs/2025/2025_processwire-installer-processwire-3-x-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/processwire-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://processwire.com/talk/topic/26286-new-website-loads-processwire-3x-installer-page-instead-of-home-page/
- https://processwire.com/docs/start/install/new/
- https://processwire.com/docs/start/install/upgrade/from-3.x/
- https://github.com/processwire/processwire/
- https://processwire.com/docs/start/install/troubleshooting/
- https://www.deployhq.com/guides/processwire
- https://processwire.com/talk/topic/29541-cve-2023-24676/
