---
title: 'dokuwiki-installer: DokuWiki Install Exposure'
cve: ''
severity: 高危
type: ''
vendor: dokuwiki
product: DokuWiki
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokuwiki-installer.yaml
biupoc_url: https://poc.biu.life/ti/8ai8iCy-XcvmCVNTrZQoog7zNsdKIIUTM1dfJz8c04ORy5mzz15YIDZTlgrr4yaY_42TEr4ZrZ-hWPQnMaU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokuwiki-installer.yaml
- https://s4e.io/tools/dokuwiki-web-installer-exposure-scanner
- https://www.dokuwiki.org/install
- https://www.dokuwiki.org/installer
- https://www.scribd.com/document/750003702/nykaa
---

# dokuwiki-installer: DokuWiki Install Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8ai8iCy-XcvmCVNTrZQoog7zNsdKIIUTM1dfJz8c04ORy5mzz15YIDZTlgrr4yaY_42TEr4ZrZ-hWPQnMaU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：DokuWiki
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

DokuWiki is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: dokuwiki-installer

info:
  name: DokuWiki Install Exposure
  author: DhiyaneshDk
  severity: high
  description: DokuWiki is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:dokuwiki:dokuwiki:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: dokuwiki
    product: dokuwiki
    shodan-query: title:"DokuWiki"
  tags: misconfig,dokuwiki,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "DokuWiki Installer"
          - "Superuser"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d1f6cb666b2aad4b3eac290436f4d958632a9eb805897dfd7417bac2f77db4ba02203be3a0a5a1d41253b25cab13327ce4ca3dcc28f391bd540bcb86f6cc99b7fc59:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dokuwiki-installer-dokuwiki-install-exposure.yaml`](../../pocs/2025/2025_dokuwiki-installer-dokuwiki-install-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dokuwiki-installer.yaml
- https://s4e.io/tools/dokuwiki-web-installer-exposure-scanner
- https://www.dokuwiki.org/install
- https://www.dokuwiki.org/installer
- https://www.scribd.com/document/750003702/nykaa
