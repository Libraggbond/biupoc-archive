---
title: 'cacti-fpd: Cacti - Full Path Disclosure'
cve: ''
severity: 低危
type: ''
vendor: cacti
product: Cacti
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-fpd.yaml
biupoc_url: https://poc.biu.life/ti/tHHSGmnQvK4TggKsix4ocQPVqQTWu4ptpXVi4BKoDaiyB4OKbcCvSG2EsleK-G_0YR009vN9w7YDxkLN
references:
- https://pentest-tools.com/vulnerabilities-exploits/cacti-full-path-disclosure_28587
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-fpd.yaml
- https://s4e.io/tools/cacti-full-path-disclosure-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20945565848
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# cacti-fpd: Cacti - Full Path Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tHHSGmnQvK4TggKsix4ocQPVqQTWu4ptpXVi4BKoDaiyB4OKbcCvSG2EsleK-G_0YR009vN9w7YDxkLN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Cacti
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected a Full Path Disclosure (FPD) in Cacti when the log file is not writable. The error message reveals the absolute path of the log file on the server.

## PoC

```yaml
id: cacti-fpd

info:
  name: Cacti - Full Path Disclosure
  author: theamanrawat
  severity: low
  description: |
    Detected a Full Path Disclosure (FPD) in Cacti when the log file is not writable. The error message reveals the absolute path of the log file on the server.
  tags: cacti,fpd,exposure,path,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/cacti/"
      - "{{BaseURL}}/index.php"
      - "{{BaseURL}}/cacti/index.php"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "System log file is not available for writing"
          - "please enable write access"
        condition: and

      - type: regex
        part: body
        regex:
          - 'Log:\s+([a-zA-Z0-9/\\_.-]+cacti\.log)'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'Log:\s+([a-zA-Z0-9/\\_.-]+cacti\.log)'
# digest: 4b0a00483046022100a93f3689580f99381d7c81463765aa800dc20745713ad152f47b08c8ea7a3d8e022100ea96b7f7ee77062bf6db5e5fc3df62ece689a2d35b5c2e95e7825b19a22b2f6e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_cacti-fpd-cacti-full-path-disclosure.yaml`](../../pocs/2026/2026_cacti-fpd-cacti-full-path-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/cacti-full-path-disclosure_28587
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-fpd.yaml
- https://s4e.io/tools/cacti-full-path-disclosure-scanner
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20945565848
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
