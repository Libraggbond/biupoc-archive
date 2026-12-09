---
title: 'ovpn-config-exposed: OVPN Configuration Download Page - Detect'
cve: ''
severity: 低危
type: ''
vendor: openvpn
product: OVPN
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ovpn-config-exposed.yaml
biupoc_url: https://poc.biu.life/ti/m_pGSysRdl07H_mDuwdciGxt1Hm2e1FGAjj1Ql72aJsLaGBAwx7Kx-IO3SrY4Uoh0cP93Z-1eDmni1nZ60ighNppBn5Q9wHqF0tWKXf0v9lRnqc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/ovpn-config-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=tess-ss
- https://github.com/projectdiscovery/nuclei-templates
---

# ovpn-config-exposed: OVPN Configuration Download Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m_pGSysRdl07H_mDuwdciGxt1Hm2e1FGAjj1Ql72aJsLaGBAwx7Kx-IO3SrY4Uoh0cP93Z-1eDmni1nZ60ighNppBn5Q9wHqF0tWKXf0v9lRnqc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：OVPN
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OVPS configuration download page was detected.

## PoC

```yaml
id: ovpn-config-exposed

info:
  name: OVPN Configuration Download Page - Detect
  author: tess
  severity: low
  description: OVPS configuration download page was detected.
  classification:
    cwe-id: CWE-200
    cpe: cpe:2.3:a:openvpn:connect:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"OVPN Config Download"
    product: connect
    vendor: openvpn
  tags: config,ovpn,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'OVPN Config Download'
          - 'Config List'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100aee525751e9a5036843ae95c9e3ce2d058d8f5dcc9b409ec39176164c011d3a8022100d2521299546a23880898d89d63b2aa21262fe5511cbc0c068f9184b650ab1df2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ovpn-config-exposed-ovpn-configuration-download-page-detect.yaml`](../../pocs/2025/2025_ovpn-config-exposed-ovpn-configuration-download-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ovpn-config-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/ovpn-config-exposed.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?author=tess-ss
- https://github.com/projectdiscovery/nuclei-templates
