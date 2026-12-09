---
title: 'beszel-unfinished-installation: Beszel Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Beszel Unfinished Installation
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/beszel-unfinished-installation.yaml
biupoc_url: https://poc.biu.life/ti/C9qyZaVSl3hTXLGVSdF513CGGWCjzu0oNr-dpOX-DtOjKbdZPEcJUd4PZo-wbkonrXWbQPnxwMpBQY2sIEMwnmMz
references:
- https://pentest-tools.com/vulnerabilities-exploits/beszel-unfinished-installation_28709
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/beszel-unfinished-installation.yaml
- https://s4e.io/tools/beszel-unfinished-installation-scanner
- https://github.com/henrygd/beszel
- https://beszel.dev/guide/hub-installation
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/c5e94c916f0d235860f0e32eeaff847d020b306c
---

# beszel-unfinished-installation: Beszel Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C9qyZaVSl3hTXLGVSdF513CGGWCjzu0oNr-dpOX-DtOjKbdZPEcJUd4PZo-wbkonrXWbQPnxwMpBQY2sIEMwnmMz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Beszel Unfinished Installation
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected Beszel server monitoring hub had an unfinished installation with no admin account configured, allowing attackers to create an admin account and gain full control.

## PoC

```yaml
id: beszel-unfinished-installation

info:
  name: Beszel Unfinished Installation
  author: 0x_Akoko
  severity: high
  description: |
    Detected Beszel server monitoring hub had an unfinished installation with no admin account configured, allowing attackers to create an admin account and gain full control.
  reference:
    - https://github.com/henrygd/beszel
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"globalThis.BESZEL"
    fofa-query: body="globalThis.BESZEL"
  tags: beszel,misconfig,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/beszel/first-run"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains(body, "\"firstRun\":true")'
        condition: and
# digest: 4a0a0047304502206a78e042c4877d8f27831d80292632bead209369c9e9616e2c864904f191307b022100c2986dc8c57d36c83b352643d4a04857671a97c305b4590925fe1275e559ec55:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_beszel-unfinished-installation-beszel-unfinished-installation.yaml`](../../pocs/2026/2026_beszel-unfinished-installation-beszel-unfinished-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/beszel-unfinished-installation.yaml
- https://pentest-tools.com/vulnerabilities-exploits/beszel-unfinished-installation_28709
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/beszel-unfinished-installation.yaml
- https://s4e.io/tools/beszel-unfinished-installation-scanner
- https://github.com/henrygd/beszel
- https://beszel.dev/guide/hub-installation
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/c5e94c916f0d235860f0e32eeaff847d020b306c
