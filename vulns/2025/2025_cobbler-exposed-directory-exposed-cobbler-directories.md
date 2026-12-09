---
title: 'cobbler-exposed-directory: Exposed Cobbler Directories'
cve: ''
severity: 中危
type: ''
vendor: ''
product: cobbler
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cobbler-exposed-directory.yaml
biupoc_url: https://poc.biu.life/ti/4kP_0J80lLsKZDifCLnMrAnTJu8nDWKEzWryXv02sJHwSijD8n68zst_Aj1kYSGNUyycZ6Rzz4HlAr12-FG-ew
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cobbler-exposed-directory.yaml
- https://hackerone.com/reports/1771051
- https://s4e.io/tools/exposed-cobbler-directories-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/3696
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://tnpitsecurity.com/blog/cobbler-multiple-vulnerabilities/
- https://security.snyk.io/package/pip/cobbler/3.3.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.5
---

# cobbler-exposed-directory: Exposed Cobbler Directories

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4kP_0J80lLsKZDifCLnMrAnTJu8nDWKEzWryXv02sJHwSijD8n68zst_Aj1kYSGNUyycZ6Rzz4HlAr12-FG-ew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cobbler
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for exposed Cobbler Directories

## PoC

```yaml
id: cobbler-exposed-directory

info:
  name: Exposed Cobbler Directories
  author: c-sh0
  severity: medium
  description: Searches for exposed Cobbler Directories
  metadata:
    max-request: 2
  tags: cobbler,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cobbler/"
      - "{{BaseURL}}/cblr/"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "Index of /cobbler"
          - "Index of /cblr"
        condition: or
# digest: 4b0a00483046022100d25dcd7f2c57a0e80e48a16fbc0764d70413e633810053d0c74169410b37144c022100a8e7b61a73b75905e9b179808bbdd7ead170a2fb1226d18167b5fcc0570425ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cobbler-exposed-directory-exposed-cobbler-directories.yaml`](../../pocs/2025/2025_cobbler-exposed-directory-exposed-cobbler-directories.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cobbler-exposed-directory.yaml
- https://hackerone.com/reports/1771051
- https://s4e.io/tools/exposed-cobbler-directories-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/3696
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://tnpitsecurity.com/blog/cobbler-multiple-vulnerabilities/
- https://security.snyk.io/package/pip/cobbler/3.3.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.8.5
