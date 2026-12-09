---
title: 'mosparo-install: mosparo Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: mosparo
product: mosparo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mosparo-install.yaml
biupoc_url: https://poc.biu.life/ti/VgsjoGwH03JAk5yKQFjks6iFfcPoKHzwYr65oiooX2E4Uah6YH3ZOK8VED0pVnIhZPeltOuy698kfyQP
references:
- https://www.scribd.com/document/750003702/nykaa
- https://s4e.io/tools/mosparo-web-installer-scanner
- https://documentation.mosparo.io/docs/installation/install/normal
- https://github.com/orgs/mosparo/discussions/216
- https://documentation.mosparo.io/docs/category/installation/install
- https://hub.docker.com/r/mosparo/mosparo
- https://mosparo.io/how-to-use/
- https://github.com/mosparo/mosparo/blob/master/README.md
- https://documentation.mosparo.io/docs/installation/install/source
- https://portalzine.de/day-5-mosparo-an-open-source-spam-protection-solution-7-days-of-docker/
---

# mosparo-install: mosparo Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VgsjoGwH03JAk5yKQFjks6iFfcPoKHzwYr65oiooX2E4Uah6YH3ZOK8VED0pVnIhZPeltOuy698kfyQP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mosparo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

mosparo is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: mosparo-install

info:
  name: mosparo Exposed Installation
  author: DhiyaneshDK
  severity: high
  description: mosparo is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:mosparo:mosparo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mosparo
    product: mosparo
    shodan-query: title:"Setup - mosparo"
  tags: misconfig,mosparo,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Setup - mosparo'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bf26a5d5d60e035fc73b64f2ac36a591ffbfaaee7f6a16c210589ca63cdcafe202205ba5b55c89afce36ac223728da6428e0a3c196d3cec6ff9700469a67f1db5894:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mosparo-install-mosparo-exposed-installation.yaml`](../../pocs/2025/2025_mosparo-install-mosparo-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mosparo-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://s4e.io/tools/mosparo-web-installer-scanner
- https://documentation.mosparo.io/docs/installation/install/normal
- https://github.com/orgs/mosparo/discussions/216
- https://documentation.mosparo.io/docs/category/installation/install
- https://hub.docker.com/r/mosparo/mosparo
- https://mosparo.io/how-to-use/
- https://github.com/mosparo/mosparo/blob/master/README.md
- https://documentation.mosparo.io/docs/installation/install/source
- https://portalzine.de/day-5-mosparo-an-open-source-spam-protection-solution-7-days-of-docker/
