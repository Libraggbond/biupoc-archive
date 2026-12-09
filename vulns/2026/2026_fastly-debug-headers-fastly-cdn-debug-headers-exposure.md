---
title: 'fastly-debug-headers: Fastly CDN Debug Headers Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Fastly CDN
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fastly-debug-headers.yaml
biupoc_url: https://poc.biu.life/ti/o_mT9x0j5q383R7Y4_T9iq8yocRqap8sFPVpLl06Uw9-iE02VqV7pDJ3wy8rCJrNJ7BS60vZ_FNpHUEycWYiWlhUuj4f
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fastly-debug-headers.yaml
- https://s4e.io/tools/fastly-cdn-debug-headers-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/55b39de403a3ceb336ee49ea7dfa69973dbb4531
- https://www.fastly.com/documentation/reference/http/http-headers/Fastly-Debug/
- https://www.fastly.com/documentation/guides/full-site-delivery/caching/checking-cache
---

# fastly-debug-headers: Fastly CDN Debug Headers Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o_mT9x0j5q383R7Y4_T9iq8yocRqap8sFPVpLl06Uw9-iE02VqV7pDJ3wy8rCJrNJ7BS60vZ_FNpHUEycWYiWlhUuj4f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Fastly CDN
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

Detected Fastly CDN debug headers being exposed when the Fastly-Debug header was sent in a request.This exposure disclosed sensitive debugging information such as cache paths, TTL values, content digests, surrogate keys, and cache server identities, which could help attackers understand CDN configuration and cache behavior.

## PoC

```yaml
id: fastly-debug-headers

info:
  name: Fastly CDN Debug Headers Exposure
  author: pussycat0x
  severity: low
  description: |
    Detected Fastly CDN debug headers being exposed when the Fastly-Debug header was sent in a request.This exposure disclosed sensitive debugging information such as cache paths, TTL values, content digests, surrogate keys, and cache server identities, which could help attackers understand CDN configuration and cache behavior.
  reference:
    - https://www.fastly.com/documentation/reference/http/http-headers/Fastly-Debug/
  metadata:
    max-request: 1
    verified: true
    shodan-query: 'X-Served-By: cache'
  tags: fastly,cdn,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    headers:
      Fastly-Debug: "1"

    matchers-condition: or
    matchers:
      - type: regex
        name: fastly-debug-path
        part: header
        regex:
          - '(?i)fastly-debug-path:\s*.+'

      - type: regex
        name: fastly-debug-ttl
        part: header
        regex:
          - '(?i)fastly-debug-ttl:\s*.+'

      - type: regex
        name: fastly-debug-digest
        part: header
        regex:
          - '(?i)fastly-debug-digest:\s*.+'
# digest: 4a0a00473045022100bc1acbc8b113494f0fa3fe06efa5682132bd5e58c45a7db4acde8d0dc75b04fe02200d5db3425739a42c12b33787dc60eb473d2be152053a6d71322ba9cda1e93912:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_fastly-debug-headers-fastly-cdn-debug-headers-exposure.yaml`](../../pocs/2026/2026_fastly-debug-headers-fastly-cdn-debug-headers-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/fastly-debug-headers.yaml
- https://s4e.io/tools/fastly-cdn-debug-headers-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/55b39de403a3ceb336ee49ea7dfa69973dbb4531
- https://www.fastly.com/documentation/reference/http/http-headers/Fastly-Debug/
- https://www.fastly.com/documentation/guides/full-site-delivery/caching/checking-cache
