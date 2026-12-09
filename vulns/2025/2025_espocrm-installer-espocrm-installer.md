---
title: 'espocrm-installer: Espocrm Installer'
cve: ''
severity: 高危
type: ''
vendor: espocrm
product: EspocrmInstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/espocrm-installer.yaml
biupoc_url: https://poc.biu.life/ti/oEKDri3ulVcmAlwgqG4MF7GUlIA585xPQoKAeGBBG6flyCWryQMAFKM_WWT-cIfZjg
references:
- https://github.com/espocrm/espocrm-installer
- https://docs.espocrm.com/administration/installation-by-script/
- https://www.espocrm.com/download/
- https://github.com/espocrm/espocrm-installer/releases
- https://docs.espocrm.com/administration/installation/
- https://hub.docker.com/r/espocrm/espocrm
---

# espocrm-installer: Espocrm Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oEKDri3ulVcmAlwgqG4MF7GUlIA585xPQoKAeGBBG6flyCWryQMAFKM_WWT-cIfZjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EspocrmInstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Espocrm is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: espocrm-installer

info:
  name: Espocrm Installer
  author: DhiyaneshDk
  severity: high
  description: Espocrm is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:espocrm:espocrm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: espocrm
    product: espocrm
    shodan-query: html:"Welcome to Espocrm"
  tags: misconfig,espocrm,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>EspoCRM Installation'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205604d84ff2f36697530cc38a5244719cb9e68274ffef14760a41b7e1d52435d6022100e8ea0571af0eb9f352048d0aedfeccbc426a108e04177bc59611db7298da8e67:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_espocrm-installer-espocrm-installer.yaml`](../../pocs/2025/2025_espocrm-installer-espocrm-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/espocrm-installer.yaml
- https://github.com/espocrm/espocrm-installer
- https://docs.espocrm.com/administration/installation-by-script/
- https://www.espocrm.com/download/
- https://github.com/espocrm/espocrm-installer/releases
- https://docs.espocrm.com/administration/installation/
- https://hub.docker.com/r/espocrm/espocrm
