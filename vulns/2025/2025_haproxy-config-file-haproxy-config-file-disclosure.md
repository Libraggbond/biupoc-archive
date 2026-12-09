---
title: 'haproxy-config-file: Haproxy Config - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: haproxy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/haproxy-config-file.yaml
biupoc_url: https://poc.biu.life/ti/ouWq_EiD9ZuT9Idp3oD9k8I5_aK4kvS5OoHo-FxfIVPmjTP8JAJJ0hvTbs7p4sMl6Odrx50RGoz-qCvG1Oy8_cJJ9AM
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/dhiyaneshdk
- https://www.haproxy.com/blog/the-four-essential-sections-of-an-haproxy-configuration
- https://docs.haproxy.org/2.8/configuration.html
- https://cbonte.github.io/haproxy-dconv/1.8/configuration.html
---

# haproxy-config-file: Haproxy Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ouWq_EiD9ZuT9Idp3oD9k8I5_aK4kvS5OoHo-FxfIVPmjTP8JAJJ0hvTbs7p4sMl6Odrx50RGoz-qCvG1Oy8_cJJ9AM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：haproxy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Haproxy Config file is exposed.

## PoC

```yaml
id: haproxy-config-file

info:
  name: Haproxy Config - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Haproxy Config file is exposed.
  reference:
    - https://www.haproxy.com/documentation/haproxy-configuration-manual/latest/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"haproxy.cfg"
  tags: exposure,files,haproxy,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/haproxy.cfg'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '/var/run/haproxy.pid'
          - 'pidfile'
        condition: and
        case-insensitive: true

      - type: word
        part: content_type
        words:
          - 'text/plain'
# digest: 4a0a0047304502205420d7aaf34898069a47e08b605a5702f871882f1e07e8310bca56a367af383f022100a64e5bf3f0341459a18b531fd560055673a3cedc472e281908efda379503c9e3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_haproxy-config-file-haproxy-config-file-disclosure.yaml`](../../pocs/2025/2025_haproxy-config-file-haproxy-config-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/haproxy-config-file.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/dhiyaneshdk
- https://www.haproxy.com/blog/the-four-essential-sections-of-an-haproxy-configuration
- https://docs.haproxy.org/2.8/configuration.html
- https://cbonte.github.io/haproxy-dconv/1.8/configuration.html
