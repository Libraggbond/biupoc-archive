---
title: 'ojs-installer: Open Journal Systems Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: openjournalsystems
product: Open Journal Systems Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ojs-installer.yaml
biupoc_url: https://poc.biu.life/ti/imQcJsA_pr156QGRxKlLsggLt-cAdEEpuxTfBGrlsccDzsyn66zHKXXBzFhITusXGGOXFwpoWGX8EuRONTBi-m-DMF3BEsvUfOs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/ojs-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=DhiyaneshGeek
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/pull/8259
---

# ojs-installer: Open Journal Systems Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/imQcJsA_pr156QGRxKlLsggLt-cAdEEpuxTfBGrlsccDzsyn66zHKXXBzFhITusXGGOXFwpoWGX8EuRONTBi-m-DMF3BEsvUfOs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Open Journal Systems Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Open Journal Systems is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ojs-installer

info:
  name: Open Journal Systems Installer - Exposure
  author: DhiyaneshDK
  severity: high
  description: Open Journal Systems is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:openjournalsystems:open_journal_systems:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: openjournalsystems
    product: open_journal_systems
    shodan-query: http.favicon.hash:2099342476
  tags: misconfig,ojs,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index/install'
      - '{{BaseURL}}/index.php/index/install'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'OJS Installation'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207608a6dddd46ff71110200a413ecefff420018830bffe8074f8a48f8706fac74022100c03c18d8739bba0ac395380b7145fd740c95d729822b320ba272089682dfab84:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ojs-installer-open-journal-systems-installer-exposure.yaml`](../../pocs/2025/2025_ojs-installer-open-journal-systems-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ojs-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/ojs-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=DhiyaneshGeek
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/pull/8259
