---
title: 'putty-private-key-disclosure: Putty Private Key Disclosure'
cve: ''
severity: 中危
type: ''
vendor: putty
product: Putty
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/putty-private-key-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/u_OqhAGHr1wL9Pmk3tUAzeOfr36WJi3MKu-oKeQwMczgIB2X_0eVSvDXz4x61U1dsuh2Xe7Nv1uzZLWTU41xtSIsjks
references:
- https://s4e.io/tools/putty-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/files/putty-private-key-disclosure.yaml
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/putty_private_key
- https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-p521-bias.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-31497
- https://www.bleepingcomputer.com/news/security/putty-ssh-client-flaw-allows-recovery-of-cryptographic-private-keys/
---

# putty-private-key-disclosure: Putty Private Key Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u_OqhAGHr1wL9Pmk3tUAzeOfr36WJi3MKu-oKeQwMczgIB2X_0eVSvDXz4x61U1dsuh2Xe7Nv1uzZLWTU41xtSIsjks) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Putty
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Putty internal user key file is exposed.

## PoC

```yaml
id: putty-private-key-disclosure

info:
  name: Putty Private Key Disclosure
  author: DhiyaneshDk,geeknik
  severity: medium
  description: Putty internal user key file is exposed.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/putty-private-key-disclosure.json
  classification:
    cpe: cpe:2.3:a:putty:putty:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 8
    vendor: putty
    product: putty
    github-query: filename:putty.ppk
  tags: exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/my.ppk"
      - "{{BaseURL}}/putty.ppk"
      - "{{BaseURL}}/{{Hostname}}.ppk"
      - "{{BaseURL}}/.ssh/putty.ppk"
      - "{{BaseURL}}/.ssh/{{Hostname}}.ppk"
      - "{{BaseURL}}/.putty/my.ppk"
      - "{{BaseURL}}/.putty/putty.ppk"
      - "{{BaseURL}}/.putty/{{Hostname}}.ppk"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "PuTTY-User-Key-File"
          - "Encryption:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100b091929520c77da83b5aa0f379d354ad570d75141c693f9c819d121497f69bce02204d8dc8327a7fc6873e80349bcb8b1718d44f2f3315eaf36bd20391f1f1b8f73d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_putty-private-key-disclosure-putty-private-key-disclosure.yaml`](../../pocs/2025/2025_putty-private-key-disclosure-putty-private-key-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/putty-private-key-disclosure.yaml
- https://s4e.io/tools/putty-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/files/putty-private-key-disclosure.yaml
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/putty_private_key
- https://www.chiark.greenend.org.uk/~sgtatham/putty/wishlist/vuln-p521-bias.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-31497
- https://www.bleepingcomputer.com/news/security/putty-ssh-client-flaw-allows-recovery-of-cryptographic-private-keys/
