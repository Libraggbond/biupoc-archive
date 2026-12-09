---
title: 'tiny-file-manager-unauth: Tiny File Manager - Unauthorized Access'
cve: ''
severity: 中危
type: ''
vendor: tinyfilemanager_project
product: Tiny File Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tiny-file-manager-unauth.yaml
biupoc_url: https://poc.biu.life/ti/UuTNowf1VqFiaUnr7TxeBoAnWw2WoxjrJibmPdrofwxYthysXK-C4N7AbUPeARgSJcbgDIsY_it45ffC4Vwmsic0D3gP-2rnTOoGIKFbrQ
references:
- https://www.tenable.com/plugins/was/114972
- https://nvd.nist.gov/vuln/detail/CVE-2022-45475
- https://github.com/advisories/GHSA-3vg4-f6rw-v3x2
- https://febinj.medium.com/tiny-file-manager-authenticated-rce-ad768d49fa0
- https://github.com/advisories/GHSA-wqww-g3x9-r7fw
- https://www.exploit-db.com/exploits/50828
- https://fluidattacks.com/advisories/mosey
- https://github.com/prasathmani/tinyfilemanager/issues/61
- https://github.com/SleepingBag945/dddd/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.8
---

# tiny-file-manager-unauth: Tiny File Manager - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UuTNowf1VqFiaUnr7TxeBoAnWw2WoxjrJibmPdrofwxYthysXK-C4N7AbUPeARgSJcbgDIsY_it45ffC4Vwmsic0D3gP-2rnTOoGIKFbrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Tiny File Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated Tiny File Manager panel was detected.

## PoC

```yaml
id: tiny-file-manager-unauth

info:
  name: Tiny File Manager - Unauthorized Access
  author: ritikchaddha,HuTa0
  severity: medium
  description: Unauthenticated Tiny File Manager panel was detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Tiny File Manager"
    zoomeye-query: app="Tiny File Manager"
  tags: misconfig,filemanager,detect,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index.php'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Tiny File Manager'
          - '<th>Actions'
          - 'New Item'
          - 'Upload'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ab1622461613fe068d785137a20b4129a4b681acafdfd752c849ad8552745e130221009df7c84b09d2cd5f51b1d78c0f67104c408d8c5d2cdbc9a81cbce8a1f9e52a6d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tiny-file-manager-unauth-tiny-file-manager-unauthorized-access.yaml`](../../pocs/2025/2025_tiny-file-manager-unauth-tiny-file-manager-unauthorized-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/tiny-file-manager-unauth.yaml
- https://www.tenable.com/plugins/was/114972
- https://nvd.nist.gov/vuln/detail/CVE-2022-45475
- https://github.com/advisories/GHSA-3vg4-f6rw-v3x2
- https://febinj.medium.com/tiny-file-manager-authenticated-rce-ad768d49fa0
- https://github.com/advisories/GHSA-wqww-g3x9-r7fw
- https://www.exploit-db.com/exploits/50828
- https://fluidattacks.com/advisories/mosey
- https://github.com/prasathmani/tinyfilemanager/issues/61
- https://github.com/SleepingBag945/dddd/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.8
