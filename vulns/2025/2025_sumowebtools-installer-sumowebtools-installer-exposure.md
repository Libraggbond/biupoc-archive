---
title: 'sumowebtools-installer: SumoWebTools Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: sumowebtools-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sumowebtools-installer.yaml
biupoc_url: https://poc.biu.life/ti/O4yn2jQ2Qerk8Xnj5BGdIUmwTriz5fFSEGnVk06V9SvjOXVFi-RdPMJT3qmcBktgrh0SdLoAvWtfpXucTLpsh4lViCQ0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sumowebtools-installer.yaml
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://s4e.io/tools/sumowebtools-web-installer-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://docs.themeluxury.com/sumowebtools/getting-started/updates/
- https://codecanyon.net/item/sumoseotools-addon-package-for-sumowebtools/46925546
---

# sumowebtools-installer: SumoWebTools Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O4yn2jQ2Qerk8Xnj5BGdIUmwTriz5fFSEGnVk06V9SvjOXVFi-RdPMJT3qmcBktgrh0SdLoAvWtfpXucTLpsh4lViCQ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sumowebtools-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SumoWebTools is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: sumowebtools-installer

info:
  name: SumoWebTools Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: SumoWebTools is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"SumoWebTools Installer"
  tags: misconfig,sumowebtools,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SumoWebTools Installer'
          - 'configure'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ec69b009c86820280aad56164e687486af73f9377573ac6534153d6ecdb8573702210099880f9d0e9d4c8d3d45b3a82252ea0018b32610d1e2584269cbe6df6ec4b04d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sumowebtools-installer-sumowebtools-installer-exposure.yaml`](../../pocs/2025/2025_sumowebtools-installer-sumowebtools-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sumowebtools-installer.yaml
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://s4e.io/tools/sumowebtools-web-installer-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://docs.themeluxury.com/sumowebtools/getting-started/updates/
- https://codecanyon.net/item/sumoseotools-addon-package-for-sumowebtools/46925546
