---
title: 'mcloud-installer: mCloud Panel - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: mcloud installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mcloud-installer.yaml
biupoc_url: https://poc.biu.life/ti/sXG2QUG3gegcXMm4FdUxOiTzyM3jA1Bdg9Hh5_8-qerFWVEKVueNz9ejD1ptAawbIBYXsBq_rfAD
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-7a5BEONi
---

# mcloud-installer: mCloud Panel - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sXG2QUG3gegcXMm4FdUxOiTzyM3jA1Bdg9Hh5_8-qerFWVEKVueNz9ejD1ptAawbIBYXsBq_rfAD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mcloud installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

mCloud installer was detected.

## PoC

```yaml
id: mcloud-installer

info:
  name: mCloud Panel - Installer
  author: ritikchaddha
  severity: critical
  description: mCloud installer was detected.
  reference:
    - https://mcloudcorp.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"mcloud-installer-web"
  tags: panel,mcloud,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/clusterList'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>mcloud-installer-web'

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008aecf54c4958fbd65dd714ebb93ac554e78e629a06c50928325c997eb807e914022100b20df1ebaaefe62ba2c719e86834939aba46b6aec47d0255795c83bd499ec12d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mcloud-installer-mcloud-panel-installer.yaml`](../../pocs/2025/2025_mcloud-installer-mcloud-panel-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mcloud-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-7a5BEONi
