---
title: 'dzzoffice-installer: DzzOffice - Installer Page Exposure'
cve: ''
severity: 高危
type: ''
vendor: dzzoffice
product: DzzOffice
published: '2026-07-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dzzoffice-installer.yaml
biupoc_url: https://poc.biu.life/ti/sleRhLalqIpYSXoTy9baUmdrddwbBe_ihbKZcT7NYVWlcfPGW42bQmRzD5s_6ytIo_5MVXTMpkFdD82dWuWIe7HDGnhUmQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/dzzoffice-installer-page-exposure_29435
- https://s4e.io/tools/dzzoffice-installer-page-exposure-7506
- https://fullhunt.io/
- https://t3rry1ng.com/blog/nuclei-poc-2026-07-03
- https://cve.imfht.com/poc?lang=en
- https://github.com/zyx0814/dzzoffice
---

# dzzoffice-installer: DzzOffice - Installer Page Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sleRhLalqIpYSXoTy9baUmdrddwbBe_ihbKZcT7NYVWlcfPGW42bQmRzD5s_6ytIo_5MVXTMpkFdD82dWuWIe7HDGnhUmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：DzzOffice
- **收录日期**：2026-07-09
- **PoC 状态**：Public

## 描述

Detects exposed DzzOffice Installation page.

## PoC

```yaml
id: dzzoffice-installer

info:
  name: DzzOffice - Installer Page Exposure
  author: ritikchaddha
  severity: high
  description: |
    Detects exposed DzzOffice Installation page.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:dzzoffice:dzzoffice:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: dzzoffice
    product: dzzoffice
    shodan-query: http.favicon.hash:-1961736892
    fofa-query:
      - title="dzzoffice"
      - icon_hash=-1961736892
  tags: misconfig,install,exposure,dzzoffice,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'DzzOffice'

      - type: word
        part: body
        words:
          - '简体中文 UTF8 版'
          - 'Simplified Chinese UTF8 version'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a68801560d23ffd50e3597926a382c79241f6ab9e7000455f0bd726ade5d8a3102203b65aaf130a49465d9d237cfafa5eb22a1a48e70e9f959975409b25a036bd6d1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dzzoffice-installer-dzzoffice-installer-page-exposure.yaml`](../../pocs/2026/2026_dzzoffice-installer-dzzoffice-installer-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dzzoffice-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dzzoffice-installer-page-exposure_29435
- https://s4e.io/tools/dzzoffice-installer-page-exposure-7506
- https://fullhunt.io/
- https://t3rry1ng.com/blog/nuclei-poc-2026-07-03
- https://cve.imfht.com/poc?lang=en
- https://github.com/zyx0814/dzzoffice
