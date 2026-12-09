---
title: 'ccm-detect: Clear-Com Core Configuration Manager Panel - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Clear-Com Core Configuration Manager Panel
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/ccm-detect.yaml
biupoc_url: https://poc.biu.life/ti/ecBN58_6lK6PhWsHUo8AZUAbFJ0yuVjxW6WlLNTJ11fdKWn6TaVUG-n1GmcEsQEBpeq06z852M_iykjxoL3-rilPiDaAg0BaxLWBm_LvYLJj8A
references:
- https://www.alibabacloud.com/docs/ccm-detect/clear-com-core-configuration-manager-panel
- https://www.alibabacloud.com/help/en/ccm-detect/clear-com-core-configuration-manager-panel
---

# ccm-detect: Clear-Com Core Configuration Manager Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ecBN58_6lK6PhWsHUo8AZUAbFJ0yuVjxW6WlLNTJ11fdKWn6TaVUG-n1GmcEsQEBpeq06z852M_iykjxoL3-rilPiDaAg0BaxLWBm_LvYLJj8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Clear-Com Core Configuration Manager Panel
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

Clear-Com Core Configuration Manager panel was detected.

## PoC

```yaml
id: ccm-detect

info:
  name: Clear-Com Core Configuration Manager Panel - Detect
  author: failOpen
  severity: low
  description: Clear-Com Core Configuration Manager panel was detected.
  reference:
    - https://www.clearcom.com/DownloadCenter/manuals/FreeSpeakII_Online_Manual/UserGuide/Content/Base/CCM/CCM.htm
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 3.7
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"CCM - Authentication Failure"
  tags: panel,clearcom,ccm,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "CCM - Authentication Failure"

      - type: status
        status:
          - 401
# digest: 4b0a00483046022100a9b07938f6b79598927aa5b6297f1c8b4086f52b7e96c9785155de699f96cfb2022100c5d693ef61bf0e7bb87922b8adfc9faaefcb0795659d8bcd06db3f640c73f8e3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ccm-detect-clear-com-core-configuration-manager-panel-detect.yaml`](../../pocs/2026/2026_ccm-detect-clear-com-core-configuration-manager-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/ccm-detect.yaml
- https://www.alibabacloud.com/docs/ccm-detect/clear-com-core-configuration-manager-panel
- https://www.alibabacloud.com/help/en/ccm-detect/clear-com-core-configuration-manager-panel
