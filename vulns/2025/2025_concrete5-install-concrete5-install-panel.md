---
title: 'concrete5-install: Concrete5 Install Panel'
cve: ''
severity: 高危
type: ''
vendor: concrete5
product: Concrete5 Install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/concrete5/concrete5-install.yaml
biupoc_url: https://poc.biu.life/ti/tKrpfR7f1nYjq1EyG8jr1te0In1PokyaTFMjJ4yJqUhKIEH4KF7Xnba85xPJA8dO4vLd-NrEXA
references:
- https://documentation.concretecms.org/tutorials/how-install-concrete5-step-step-manual-installation-guide
- https://www.awardspace.com/kb/how-to-install-concrete5/
- https://legacy-documentation.concrete5.org/tutorials/installing-concrete5-on-wamp-windows-local-server
- https://github.com/concretecms/concrete5-cpanel
- https://www.icdsoft.com/en/kb/view/2080_installing_concrete_cms_version_8_5_5
- https://www.interserver.net/tips/kb/install-concrete5-manually-cpanel-server/
- https://kb.hosting.com/docs/installing-concrete-cms-manually
- https://www.youtube.com/watch?v=n7kajYNmicA
- https://cp.avatava.com/index.php/knowledgebase/4096/How-to-Install-Concrete5-via-Softaculous-in-cPanel.html
- https://www.scribd.com/document/750003702/nykaa
---

# concrete5-install: Concrete5 Install Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tKrpfR7f1nYjq1EyG8jr1te0In1PokyaTFMjJ4yJqUhKIEH4KF7Xnba85xPJA8dO4vLd-NrEXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Concrete5 Install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Concrete5 installation panel was discovered.

## PoC

```yaml
id: concrete5-install

info:
  name: Concrete5 Install Panel
  author: osamahamad,princechaddha
  severity: critical
  description: A Concrete5 installation panel was discovered.
  reference:
    - https://documentation.concretecms.org/developers/introduction/installing-concrete-cms
  classification:
    cpe: cpe:2.3:a:concrete5:concrete5:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: concrete5
    product: concrete5
    shodan-query:
      - http.title:"Install concrete5"
      - cpe:"cpe:2.3:a:concrete5:concrete5"
      - http.title:"install concrete5"
      - http.title:"concrete5"
    fofa-query:
      - title="install concrete5"
      - title="concrete5"
    google-query:
      - intitle:"concrete5"
      - intitle:"install concrete5"
  tags: panel,install,concrete,cms,concrete5,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php/install"
      - "{{BaseURL}}/concrete5/index.php/install"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Install concrete5</title>'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'Version ([0-9.]+)'
# digest: 4a0a00473045022100dca51ad8ab56c16831c3d200c8985712a55b608e043e6c11c942c546941b72c3022004ca9ff9e4a9c4676c61f2a4d1d250ce34e54c3006d6d793369807b0332c2263:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_concrete5-install-concrete5-install-panel.yaml`](../../pocs/2025/2025_concrete5-install-concrete5-install-panel.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/concrete5/concrete5-install.yaml
- https://documentation.concretecms.org/tutorials/how-install-concrete5-step-step-manual-installation-guide
- https://www.awardspace.com/kb/how-to-install-concrete5/
- https://legacy-documentation.concrete5.org/tutorials/installing-concrete5-on-wamp-windows-local-server
- https://github.com/concretecms/concrete5-cpanel
- https://www.icdsoft.com/en/kb/view/2080_installing_concrete_cms_version_8_5_5
- https://www.interserver.net/tips/kb/install-concrete5-manually-cpanel-server/
- https://kb.hosting.com/docs/installing-concrete-cms-manually
- https://www.youtube.com/watch?v=n7kajYNmicA
- https://cp.avatava.com/index.php/knowledgebase/4096/How-to-Install-Concrete5-via-Softaculous-in-cPanel.html
- https://www.scribd.com/document/750003702/nykaa
