---
title: 'ntop-panel-exposed: ntop Network Traffix Exposed'
cve: ''
severity: ''
type: ''
vendor: ntop
product: ntop panel exposed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntop-panel-exposed.yaml
biupoc_url: https://poc.biu.life/ti/hpu6fkyNTTRL0HbBxhutpkzJHXacGhES1_n3fns2cCsFiuWSzdNFAue1icBYV9N9a1U6I_DNKesB-MmDJuCLvoZ3
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/ntop-panel-exposed.yaml
- https://www.ntop.org/
- https://www.ntop.org/guides/ntopng/
- https://pentest-tools.com/vulnerabilities-exploits/ntopng-default-login_29055
---

# ntop-panel-exposed: ntop Network Traffix Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hpu6fkyNTTRL0HbBxhutpkzJHXacGhES1_n3fns2cCsFiuWSzdNFAue1icBYV9N9a1U6I_DNKesB-MmDJuCLvoZ3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：ntop panel exposed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: ntop-panel-exposed

info:
  name: ntop Network Traffix Exposed
  author: tess
  severity: unknown
  classification:
    cpe: cpe:2.3:a:ntop:ntopng:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: ntop
    product: ntopng
    shodan-query: title:"Configure ntop"
  tags: misconfig,ntop,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Configure ntop"
          - "directory is properly installed"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a5e7f3f04046f699c2d3ff04e387a69cfc183b948129a1930372c4df7363d120022100bb8617801c4d55a96e2a94a019f4761c26199f132edec287055a55f1b4d8bb1e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ntop-panel-exposed-ntop-network-traffix-exposed.yaml`](../../pocs/2025/2025_ntop-panel-exposed-ntop-network-traffix-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntop-panel-exposed.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/ntop-panel-exposed.yaml
- https://www.ntop.org/
- https://www.ntop.org/guides/ntopng/
- https://pentest-tools.com/vulnerabilities-exploits/ntopng-default-login_29055
