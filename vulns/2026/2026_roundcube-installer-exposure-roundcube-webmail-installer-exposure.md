---
title: 'roundcube-installer-exposure: Roundcube Webmail Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Roundcube Webmail Installer
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/roundcube-installer-exposure.yaml
biupoc_url: https://poc.biu.life/ti/NaXlT17eQM-UbusQ-e043-gybBM_2KVdPAxJPpeWSi2NSXXzEw7D8NRZS64XphhHCHBULS0N9_Z6R40bbmAa08zBcilTHs9cF-p8
references:
- https://s4e.io/tools/roundcube-webmail-installer-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/roundcube-installer-exposure.yaml
---

# roundcube-installer-exposure: Roundcube Webmail Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NaXlT17eQM-UbusQ-e043-gybBM_2KVdPAxJPpeWSi2NSXXzEw7D8NRZS64XphhHCHBULS0N9_Z6R40bbmAa08zBcilTHs9cF-p8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Roundcube Webmail Installer
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects exposure of the Roundcube Webmail installer interface. Public access to this installer may allow attackers to reconfigure the webmail application, potentially leading to email account compromise or the disclosure of sensitive configuration details.

## PoC

```yaml
id: roundcube-installer-exposure

info:
  name: Roundcube Webmail Installer - Exposure
  author: theamanrawat
  severity: high
  description: |
    Detects exposure of the Roundcube Webmail installer interface. Public access to this installer may allow attackers to reconfigure the webmail application, potentially leading to email account compromise or the disclosure of sensitive configuration details.
  reference:
    - https://roundcube.net/
    - https://github.com/roundcube/roundcubemail/wiki/Installation
  metadata:
    verified: true
    max-request: 2
  tags: roundcube,webmail,installer,config,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/installer/"
      - "{{BaseURL}}/installer/index.php?_step=2"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Roundcube Webmail Installer", "wiki/Installation", "General configuration")'
        condition: and
# digest: 4b0a00483046022100941e83a2f629e9754cd1fff05dc693d6777e44edf4cd59233f0b49e16af0d6ef022100f001a87ea7acf65f9236b1cbd55b3800d4c8f298808c65d8cff4f52735feacd2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_roundcube-installer-exposure-roundcube-webmail-installer-exposure.yaml`](../../pocs/2026/2026_roundcube-installer-exposure-roundcube-webmail-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/roundcube-installer-exposure.yaml
- https://s4e.io/tools/roundcube-webmail-installer-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/roundcube-installer-exposure.yaml
