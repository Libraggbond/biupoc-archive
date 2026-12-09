---
title: 'dnsmasq-config: Dnsmasq Config - File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: dnsmasq
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/dnsmasq-config.yaml
biupoc_url: https://poc.biu.life/ti/effdc1WNP_QMig3xYbG4DDFJMbC1kDJ-M4YtFTxskYNsyB1PaEQk_B9PuuWVwMgP6dYM2vkQwdRXd7e3kuhadg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/dnsmasq-config.yaml
---

# dnsmasq-config: Dnsmasq Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/effdc1WNP_QMig3xYbG4DDFJMbC1kDJ-M4YtFTxskYNsyB1PaEQk_B9PuuWVwMgP6dYM2vkQwdRXd7e3kuhadg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：dnsmasq
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dnsmasq Config file is exposed.

## PoC

```yaml
id: dnsmasq-config

info:
  name: Dnsmasq Config - File Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    Dnsmasq Config file is exposed.
  reference:
    - https://github.com/imp/dnsmasq/blob/master/dnsmasq.conf.example
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="dnsmasq.conf" && title="index"
  tags: exposure,dnsmasq,files,config,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/dnsmasq.conf'

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(content_type, "application/octet-stream","application/x-zip-compressed","text/plain")'
          - 'contains_all(body, "server=/","ipset=/")'
        condition: and

      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(content_type, "application/octet-stream","application/x-zip-compressed","text/plain")'
          - 'contains_all(body, "dhcp-range=","dhcp-authoritative")'
        condition: and
# digest: 490a004630440220787b956bbcfeaef7a52a8ae57326809920b5fb96ebd8b53b678638f193a7d6d4022007dcf5af01982b36e9598f3a641679ad2009f43e557f111ee850c74cb9e555e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dnsmasq-config-dnsmasq-config-file-disclosure.yaml`](../../pocs/2025/2025_dnsmasq-config-dnsmasq-config-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/dnsmasq-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/dnsmasq-config.yaml
