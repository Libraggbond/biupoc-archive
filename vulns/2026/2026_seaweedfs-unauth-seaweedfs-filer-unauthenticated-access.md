---
title: 'seaweedfs-unauth: SeaweedFS Filer - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SeaweedFS Filer
published: '2026-07-31'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/seaweedfs-unauth.yaml
biupoc_url: https://poc.biu.life/ti/tvpSoo82WiOvr0xJ1ea8I5NLE5wKde4XfienHgLoY4AJCH9jcUAGnnYFPNaOesTsvwLZ-W98pV-f2CLjQtxR2HZxu4sX8cE4ht8
references:
- https://github.com/projectdiscovery/nuclei-templates/pull/16300
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/26628842342
- https://github.com/seaweedfs/seaweedfs/issues/8393
- https://github.com/seaweedfs/seaweedfs/security
- https://github.com/seaweedfs/seaweedfs/pull/9514
- https://github-wiki-see.page/m/seaweedfs/seaweedfs/wiki/Security-Overview
- https://github.com/seaweedfs/seaweedfs/blob/master/weed/command/scaffold/security.toml
- https://github.com/seaweedfs/seaweedfs/wiki/Filer-JWT-Use
- https://github.com/seaweedfs/seaweedfs/wiki/Simplest-S3-Bucket-and-User-Setup
- https://deepwiki.com/seaweedfs/seaweedfs/3.1-http-rest-api
---

# seaweedfs-unauth: SeaweedFS Filer - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tvpSoo82WiOvr0xJ1ea8I5NLE5wKde4XfienHgLoY4AJCH9jcUAGnnYFPNaOesTsvwLZ-W98pV-f2CLjQtxR2HZxu4sX8cE4ht8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SeaweedFS Filer
- **收录日期**：2026-07-31
- **PoC 状态**：Public

## 描述

SeaweedFS Filer interface is exposed without authentication.Unauthenticated users may be able to upload, modify, or access files, potentially leading to malicious file hosting, data exposure, or remote compromise.

## PoC

```yaml
id: seaweedfs-unauth

info:
  name: SeaweedFS Filer - Unauthenticated Access
  author: Th3l0newolf
  severity: high
  description: |
    SeaweedFS Filer interface is exposed without authentication.Unauthenticated users may be able to upload, modify, or access files, potentially leading to malicious file hosting, data exposure, or remote compromise.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cwe-id: CWE-306
  metadata:
    max-request: 1
    verified: true
    shodan-query: html:"SeaweedFS Filer"
  tags: panel,seaweedfs,filer,storage,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - "<title>\\s*SeaweedFS Filer.*</title>"

      - type: word
        part: body
        words:
          - "</span> New Folder"
          - "</span> Upload"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200ed1f94eb0aaff409e64aeb9d34798843e00f92fdece6e52cdef13ffe2e59b5c022100fc85998dde4005045b2d6e1dae33e21a3398b6acb2b7b636845dda9fb0960a9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_seaweedfs-unauth-seaweedfs-filer-unauthenticated-access.yaml`](../../pocs/2026/2026_seaweedfs-unauth-seaweedfs-filer-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/seaweedfs-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates/pull/16300
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/26628842342
- https://github.com/seaweedfs/seaweedfs/issues/8393
- https://github.com/seaweedfs/seaweedfs/security
- https://github.com/seaweedfs/seaweedfs/pull/9514
- https://github-wiki-see.page/m/seaweedfs/seaweedfs/wiki/Security-Overview
- https://github.com/seaweedfs/seaweedfs/blob/master/weed/command/scaffold/security.toml
- https://github.com/seaweedfs/seaweedfs/wiki/Filer-JWT-Use
- https://github.com/seaweedfs/seaweedfs/wiki/Simplest-S3-Bucket-and-User-Setup
- https://deepwiki.com/seaweedfs/seaweedfs/3.1-http-rest-api
