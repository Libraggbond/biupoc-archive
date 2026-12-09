---
title: 'unauth-ckfinder: CKFinder - Unauthenticated Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CKFinder
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-ckfinder.yaml
biupoc_url: https://poc.biu.life/ti/6neRUCp6CvJy66Ac-88Xc148QUoX94IiuZJUR2YKD56NtksIyIHynCiOF5X_ESxmIzrXNLO2HxzUlA5MiQHQqSV_mydC
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-ckfinder.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/d3a75b20f16b7d5d74de26d41988e75e1ba895ed
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# unauth-ckfinder: CKFinder - Unauthenticated Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6neRUCp6CvJy66Ac-88Xc148QUoX94IiuZJUR2YKD56NtksIyIHynCiOF5X_ESxmIzrXNLO2HxzUlA5MiQHQqSV_mydC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CKFinder
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The CKFinder file manager was found to be exposed without authentication, allowing unauthenticated users to directly access its web interface. Due to this misconfiguration, attackers were able to browse server directories, upload arbitrary files, and manage existing files.

## PoC

```yaml
id: unauth-ckfinder

info:
  name: CKFinder - Unauthenticated Exposure
  author: Amjad Ali
  severity: high
  description: |
    The CKFinder file manager was found to be exposed without authentication, allowing unauthenticated users to directly access its web interface. Due to this misconfiguration, attackers were able to browse server directories, upload arbitrary files, and manage existing files.
  reference:
    - https://cksource.com/ckfinder
    - https://owasp.org/Top10/A01_2021-Broken_Access_Control/
  metadata:
    verified: true
    max-request: 1
    google-query: inurl:ckfinder/ckfinder.html ext:html
  tags: ckfinder,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ckfinder/ckfinder.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>CKFinder</title>"
          - "CKFinderFrameWindow"
          - "var ckfinder = new CKFinder"
          - "CKFinder.start()"
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        group: 1
        regex:
          - "<title>([^<]+)</title>"
# digest: 4a0a0047304502210098077d56223a3072675aeed8efd54309db7395ec70c2ddfee8e8ef63eaa5f87d02207d2bd31eb6c6a7092a8a2471cabb14aa6c419f38edef6f564b29aa24f96378ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-ckfinder-ckfinder-unauthenticated-exposure.yaml`](../../pocs/2025/2025_unauth-ckfinder-ckfinder-unauthenticated-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-ckfinder.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/d3a75b20f16b7d5d74de26d41988e75e1ba895ed
- https://github.com/projectdiscovery/nuclei-templates/releases
