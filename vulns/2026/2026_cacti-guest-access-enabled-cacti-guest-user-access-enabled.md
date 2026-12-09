---
title: 'cacti-guest-access-enabled: Cacti - Guest User Access Enabled'
cve: ''
severity: 中危
type: ''
vendor: cacti
product: Cacti
published: '2026-01-27'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-guest-access-enabled.yaml
biupoc_url: https://poc.biu.life/ti/4qVWeplAemDKoCWOf5k58qFI28b8Vb7b3_PPYb7aoDFJloAsM_1GX7QWFPlBb7TfxiF3eMcbyiNxk9PZjOZoUaDupWlcnhkKQQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-guest-access-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/cacti-guest-user-access-enabled_28732
- https://s4e.io/tools/cacti-guest-user-access-enabled-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://files.cacti.net/docs/html/guest_access.html
- https://forums.cacti.net/viewtopic.php?t=44850
- https://github.com/Cacti/cacti/issues/1135
---

# cacti-guest-access-enabled: Cacti - Guest User Access Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4qVWeplAemDKoCWOf5k58qFI28b8Vb7b3_PPYb7aoDFJloAsM_1GX7QWFPlBb7TfxiF3eMcbyiNxk9PZjOZoUaDupWlcnhkKQQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Cacti
- **收录日期**：2026-01-27
- **PoC 状态**：Public

## 描述

Cacti instance has guest user access enabled, allowing unauthenticated users to access graph_view.php and potentially other resources.

## PoC

```yaml
id: cacti-guest-access-enabled

info:
  name: Cacti - Guest User Access Enabled
  author: DhiyaneshDk
  severity: medium
  description: |
    Cacti instance has guest user access enabled, allowing unauthenticated users to access graph_view.php and potentially other resources.
  metadata:
    verified: true
    max-request: 1
    vendor: cacti
    product: cacti
    shodan-query: html:"graph_view.php" html:"cacti"
  tags: cacti,misconfig,unauth,guest-access,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/graph_view.php"
      - "{{BaseURL}}/cacti/graph_view.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Tree Mode"
          - "List Mode"
          - "Preview Mode"
        condition: or

      - type: word
        part: body
        words:
          - "Login to Cacti"
          - "Please enter your Cacti"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a0047304502201ad03c6726cb05d22a5c9be99de528ebdf1af4ef47a166ec555ea852752a50af02210094766b3ed8e955c88b778b7e4c205e57f25ea868e4e2a2d020ff650c55d57a3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_cacti-guest-access-enabled-cacti-guest-user-access-enabled.yaml`](../../pocs/2026/2026_cacti-guest-access-enabled-cacti-guest-user-access-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cacti-guest-access-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/cacti-guest-user-access-enabled_28732
- https://s4e.io/tools/cacti-guest-user-access-enabled-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://files.cacti.net/docs/html/guest_access.html
- https://forums.cacti.net/viewtopic.php?t=44850
- https://github.com/Cacti/cacti/issues/1135
