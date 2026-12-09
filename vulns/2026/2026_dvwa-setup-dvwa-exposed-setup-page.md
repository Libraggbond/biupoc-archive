---
title: 'dvwa-setup: DVWA Exposed Setup Page'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ''
published: '2026-11-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dvwa-setup.yaml
biupoc_url: https://poc.biu.life/ti/pAqkRBd2L_cHgpflTQj6RWwhSbcSGcskiRx7r7i8W_1KUEjVvdrvVRuH0o9iaR7835hLt3jrDPdZ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dvwa-setup.yaml
---

# dvwa-setup: DVWA Exposed Setup Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pAqkRBd2L_cHgpflTQj6RWwhSbcSGcskiRx7r7i8W_1KUEjVvdrvVRuH0o9iaR7835hLt3jrDPdZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-11-09
- **PoC 状态**：Public

## 描述

A Damn Vulnerable Web Application (DVWA) setup page is exposed. An unauthenticated attacker can use the setup page to reset the database, which restores the default credentials (admin:password), and the page discloses database configuration details.

## PoC

```yaml
id: dvwa-setup

info:
  name: DVWA Exposed Setup Page
  author: mayoubmalik1-blip
  severity: high
  description: A Damn Vulnerable Web Application (DVWA) setup page is exposed. An unauthenticated attacker can use the setup page to reset the database, which restores the default credentials (admin:password), and the page discloses database configuration details.
  reference:
    - https://github.com/digininja/DVWA
  metadata:
    max-request: 1
    shodan-query: "title:dvwa"
  tags: dvwa,setup,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/setup.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Database Setup'
          - 'Create / Reset Database'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022011df573174d156129ab2818272bef126c6cd7c37b0fafae46345a3a4e0c43ede022026fb4311524c8619a0f70fb2807257c84c54d94452f5a7a7fc8fecd2f86e9bb4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dvwa-setup-dvwa-exposed-setup-page.yaml`](../../pocs/2026/2026_dvwa-setup-dvwa-exposed-setup-page.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dvwa-setup.yaml
