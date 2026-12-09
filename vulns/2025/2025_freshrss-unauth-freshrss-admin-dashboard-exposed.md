---
title: 'freshrss-unauth: Freshrss Admin Dashboard - Exposed'
cve: ''
severity: 高危
type: ''
vendor: freshrss
product: Fresh rss
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/freshrss-unauth.yaml
biupoc_url: https://poc.biu.life/ti/3LyyE1EMV3utwh6E3N003dPA5AJI1Sf6techsiwNqTmJerBTSdcsn1jo2OAt0TQQv3f7XtOG4phe0kfPlH5SMYywM4mYlg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/freshrss-unauth.yaml
- https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-jf4v-f8p2-8xvq
- https://cvefeed.io/vuln/detail/CVE-2025-54591
- https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-h625-ghr3-jppq
- https://freshrss.github.io/FreshRSS/en/admins/09_AccessControl.html
---

# freshrss-unauth: Freshrss Admin Dashboard - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3LyyE1EMV3utwh6E3N003dPA5AJI1Sf6techsiwNqTmJerBTSdcsn1jo2OAt0TQQv3f7XtOG4phe0kfPlH5SMYywM4mYlg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Fresh rss
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Freshrss Admin Dashboard has been exposed.

## PoC

```yaml
id: freshrss-unauth

info:
  name: Freshrss Admin Dashboard - Exposed
  author: ritikchaddha
  severity: high
  description: |
    Freshrss Admin Dashboard has been exposed.
  classification:
    cpe: cpe:2.3:a:freshrss:freshrss:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: freshrss
    product: freshrss
    shodan-query: title:"Freshrss"
  tags: freshrss,misconfig,unauth,exposed,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/i/?a=logs"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'a=logout'
          - 'FreshRSS'
          - 'c=user&amp;a=profile'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210096167d5e5653a204a28648462fe323dba274c6238fcb6917bb9c582f3a8782a8022100e85028aea7049fffc492a349843180899aacc102d3e8cc711961d8db8e357eae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_freshrss-unauth-freshrss-admin-dashboard-exposed.yaml`](../../pocs/2025/2025_freshrss-unauth-freshrss-admin-dashboard-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/freshrss-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/freshrss-unauth.yaml
- https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-jf4v-f8p2-8xvq
- https://cvefeed.io/vuln/detail/CVE-2025-54591
- https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-h625-ghr3-jppq
- https://freshrss.github.io/FreshRSS/en/admins/09_AccessControl.html
