---
title: 'bitbucket-public-repository: Atlassian Bitbucket Public Repository Exposure'
cve: ''
severity: 低危
type: ''
vendor: atlassian
product: Atlassian Bitbucket
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/bitbucket-public-repository.yaml
biupoc_url: https://poc.biu.life/ti/SNeTj9QeBz3b-rFoTtGW89z0HVxNpaV62CntkT_piRCTThZjezoxoxKEVTiqIUhWzMjyigl1LXC-D040G8u8mew17IyFRqB0UvYjW5zrc-fK
references:
- https://www.tenable.com/plugins/was/114569
- https://trufflesecurity.com/blog/scanning-2-6-million-public-bitbucket-cloud-repositories-for-secrets
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://confluence.atlassian.com/bitbucketserver/allowing-public-access-to-code-776639799.html
- https://support.atlassian.com/bitbucket-cloud/docs/set-repository-privacy-and-forking-options/
- https://www.assetnote.io/resources/research/breaking-bitbucket-pre-auth-remote-command-execution-cve-2022-36804
- https://www.rapid7.com/blog/post/2022/09/20/cve-2022-36804-easily-exploitable-vulnerability-in-atlassian-bitbucket-server-and-data-center/
- https://s4e.io/tools/atlassian-bitbucket-exposure-scanner
- https://support.atlassian.com/bitbucket-cloud/kb/disable-public-repository-setting-at-the-project-level/
---

# bitbucket-public-repository: Atlassian Bitbucket Public Repository Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SNeTj9QeBz3b-rFoTtGW89z0HVxNpaV62CntkT_piRCTThZjezoxoxKEVTiqIUhWzMjyigl1LXC-D040G8u8mew17IyFRqB0UvYjW5zrc-fK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Atlassian Bitbucket
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bitbucket Public Repository is exposed.

## PoC

```yaml
id: bitbucket-public-repository

info:
  name: Atlassian Bitbucket Public Repository Exposure
  author: DhiyaneshDk
  severity: low
  description: Bitbucket Public Repository is exposed.
  classification:
    cpe: cpe:2.3:a:atlassian:bitbucket:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: atlassian
    product: bitbucket
    shodan-query: http.component:"Bitbucket"
  tags: misconfig,bitbucket,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/repos?visibility=public"
      - "{{BaseURL}}/bitbucket/repos?visibility=public"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Public Repositories - Bitbucket'

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202364b4c868720d445c8292216e5437cff85faa7363ad33bd664388193574585e022100a3d5b1f3c1b2c0cde53693eee1941db42ed846f22da4c1d087cfcb2e61f47148:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bitbucket-public-repository-atlassian-bitbucket-public-repository-exposure.yaml`](../../pocs/2025/2025_bitbucket-public-repository-atlassian-bitbucket-public-repository-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/bitbucket-public-repository.yaml
- https://www.tenable.com/plugins/was/114569
- https://trufflesecurity.com/blog/scanning-2-6-million-public-bitbucket-cloud-repositories-for-secrets
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://confluence.atlassian.com/bitbucketserver/allowing-public-access-to-code-776639799.html
- https://support.atlassian.com/bitbucket-cloud/docs/set-repository-privacy-and-forking-options/
- https://www.assetnote.io/resources/research/breaking-bitbucket-pre-auth-remote-command-execution-cve-2022-36804
- https://www.rapid7.com/blog/post/2022/09/20/cve-2022-36804-easily-exploitable-vulnerability-in-atlassian-bitbucket-server-and-data-center/
- https://s4e.io/tools/atlassian-bitbucket-exposure-scanner
- https://support.atlassian.com/bitbucket-cloud/kb/disable-public-repository-setting-at-the-project-level/
