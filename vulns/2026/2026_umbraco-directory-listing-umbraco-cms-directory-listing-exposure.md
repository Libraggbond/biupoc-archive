---
title: 'umbraco-directory-listing: Umbraco CMS - Directory Listing Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Umbraco CMS
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-directory-listing.yaml
biupoc_url: https://poc.biu.life/ti/PR69ooxaeH6wPqBpAzR6lIVFar6lGPin0VzlmSXZENn1GrliibFV8W_zpz7LLHatFP-YDp3jtZLDxk5FZ94VShg8tC9_xNpn9FkWDEU
references:
- https://pentest-tools.com/vulnerabilities-exploits/umbraco-cms-directory-listing-exposure_28678
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/umbraco-directory-listing.yaml
- https://docs.umbraco.com/umbraco-cms/reference/security/security-hardening
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# umbraco-directory-listing: Umbraco CMS - Directory Listing Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PR69ooxaeH6wPqBpAzR6lIVFar6lGPin0VzlmSXZENn1GrliibFV8W_zpz7LLHatFP-YDp3jtZLDxk5FZ94VShg8tC9_xNpn9FkWDEU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Umbraco CMS
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected directory listing enabled on sensitive Umbraco CMS directories, potentially exposing configuration files, logs, backups, and other sensitive data.

## PoC

```yaml
id: umbraco-directory-listing

info:
  name: Umbraco CMS - Directory Listing Exposure
  author: DhiyaneshDk
  severity: medium
  description: |
    Detected directory listing enabled on sensitive Umbraco CMS directories, potentially exposing configuration files, logs, backups, and other sensitive data.
  reference:
    - https://docs.umbraco.com/umbraco-cms/reference/security/security-hardening
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-548
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.html:"umbraco"
  tags: umbraco,misconfig,exposure,cms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/App_Data/"
      - "{{BaseURL}}/App_Plugins/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "/App_Plugins/", "[To Parent Directory]")'
        condition: and
# digest: 4a0a0047304502205d789351294aee1cff416c17d09d17c7dabff2566126e1d494f5f94eedf71d24022100c7468a9a15dc89f7313989881e8c5fa40c94c7ad65c0de0adbbfe8f66059aa9d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_umbraco-directory-listing-umbraco-cms-directory-listing-exposure.yaml`](../../pocs/2026/2026_umbraco-directory-listing-umbraco-cms-directory-listing-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/umbraco-directory-listing.yaml
- https://pentest-tools.com/vulnerabilities-exploits/umbraco-cms-directory-listing-exposure_28678
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/umbraco-directory-listing.yaml
- https://docs.umbraco.com/umbraco-cms/reference/security/security-hardening
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
