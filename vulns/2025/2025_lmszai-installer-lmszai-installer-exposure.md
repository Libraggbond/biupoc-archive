---
title: 'lmszai-installer: LMSZAI Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: LMSZAI Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lmszai-installer.yaml
biupoc_url: https://poc.biu.life/ti/tWNPHRJS54Lt_tQcQhPVNR17qEnHqtM5A3faerNMtzSoyDeBhfVSVyaUU-jYOBPhNHzTAczUiU-uaxOLTw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://sploitus.com/exploit?id=PACKETSTORM:179653
- https://www.scribd.com/document/750003702/nykaa
- https://lmszai-doc.zainikthemes.com/
- https://www.zainiklab.com/lmszai-learning-management-system
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lmszai-installer.yaml
---

# lmszai-installer: LMSZAI Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tWNPHRJS54Lt_tQcQhPVNR17qEnHqtM5A3faerNMtzSoyDeBhfVSVyaUU-jYOBPhNHzTAczUiU-uaxOLTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：LMSZAI Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

LMSZAI is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: lmszai-installer

info:
  name: LMSZAI Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: LMSZAI is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"LMSZAI - Learning Management System"
  tags: misconfig,blesta,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'LMSZAI - Learning Management System'
          - 'Configuaration'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ab4a3b1861acef55d1380e8f2b2f2b8e36286bda9c03ce1c02986fa4e8396c6b02206b9656087e26a711391d7909ef2aae948a8fd1b0a12ed234ceaac98bc6a5c35f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lmszai-installer-lmszai-installer-exposure.yaml`](../../pocs/2025/2025_lmszai-installer-lmszai-installer-exposure.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
- https://sploitus.com/exploit?id=PACKETSTORM:179653
- https://www.scribd.com/document/750003702/nykaa
- https://lmszai-doc.zainikthemes.com/
- https://www.zainiklab.com/lmszai-learning-management-system
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/lmszai-installer.yaml
