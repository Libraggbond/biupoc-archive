---
title: 'directory-listing-no-host-header: Directory Listing - No Host header'
cve: ''
severity: ''
type: ''
vendor: ''
product: directory-listing-no-host-header
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/directory-listing-no-host-header.yaml
biupoc_url: https://poc.biu.life/ti/QMmrY94zTi-ZiGr-LHDmRkz5eJBgt2dJ8dS1sUCPaPZDcMmmHMqWd08zWzKAvwT4fLwmDXla70lHY7omEuO-iS9LOchSf78hPMRxgbA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/directory-listing-no-host-header.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
---

# directory-listing-no-host-header: Directory Listing - No Host header

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QMmrY94zTi-ZiGr-LHDmRkz5eJBgt2dJ8dS1sUCPaPZDcMmmHMqWd08zWzKAvwT4fLwmDXla70lHY7omEuO-iS9LOchSf78hPMRxgbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：directory-listing-no-host-header
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The HTTP server is configured to list files in the root directory when no Host header is provided.

## PoC

```yaml
id: directory-listing-no-host-header

info:
  name: Directory Listing - No Host header
  author: kazet
  severity: unknown
  description: |
    The HTTP server is configured to list files in the root directory when no Host header is provided.
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,listing,vuln

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET / HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - '!contains_any(body,"<title>Index of","<title>Directory listing of")'
        internal: true

  - raw:
      - |+
        @Host: {{Hostname}}
        GET / HTTP/1.0

    unsafe: true

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body,"<title>Index of","<title>Directory listing of")'
          - 'status_code == 200'
        condition: and
# digest: 490a0046304402201235a7cbb230295e8ddabb0a2545a4b8bf08b6a136f5411327488db589034719022007ae48ead5b65f7ad1cb27e450e2511625a3fe5b1fac509da984c73e975108b8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_directory-listing-no-host-header-directory-listing-no-host-header.yaml`](../../pocs/2025/2025_directory-listing-no-host-header-directory-listing-no-host-header.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/directory-listing-no-host-header.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
