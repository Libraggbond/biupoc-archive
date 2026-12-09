---
title: 'mitmweb-unauth: mitmweb - Unauthenticated Web Interface Access'
cve: ''
severity: 高危
type: ''
vendor: mitmproxy
product: mitmproxy
published: '2026-12-06'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mitmweb-unauth.yaml
biupoc_url: https://poc.biu.life/ti/1dc1gY6oSey_DP5_-6_FoGEUBPCb8c0Z4u7yDwK3NcECHb_Bv9PyW-T47Oo9AepGWmjv3_VTboTS2iDYknjJZ2kho3_NMTxKI3Fjo2A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mitmweb-unauth.yaml
---

# mitmweb-unauth: mitmweb - Unauthenticated Web Interface Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1dc1gY6oSey_DP5_-6_FoGEUBPCb8c0Z4u7yDwK3NcECHb_Bv9PyW-T47Oo9AepGWmjv3_VTboTS2iDYknjJZ2kho3_NMTxKI3Fjo2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mitmproxy
- **收录日期**：2026-12-06
- **PoC 状态**：Public

## 描述

mitmweb, the web interface of the mitmproxy intercepting proxy, had no authentication before mitmproxy 11.1.2. An exposed mitmweb without authentication lets anyone read every intercepted request and response, including credentials and session cookies of the proxied clients, and change proxy options, replay or modify flows through its API.

## PoC

```yaml
id: mitmweb-unauth

info:
  name: mitmweb - Unauthenticated Web Interface Access
  author: franco944796
  severity: high
  description: |
    mitmweb, the web interface of the mitmproxy intercepting proxy, had no authentication before mitmproxy 11.1.2. An exposed mitmweb without authentication lets anyone read every intercepted request and response, including credentials and session cookies of the proxied clients, and change proxy options, replay or modify flows through its API.
  remediation: |
    Upgrade mitmproxy to 11.1.2 or later so that mitmweb requires its authentication token (or set web_password), keep web_host bound to localhost, and do not expose the web interface to untrusted networks.
  reference:
    - https://github.com/mitmproxy/mitmproxy/blob/main/CHANGELOG.md
    - https://github.com/mitmproxy/mitmproxy/security/advisories/GHSA-wg33-5h85-7q5p
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: mitmproxy
    product: mitmproxy
    fofa-query: body="mitmproxy" && body="contentViews"
  tags: mitmweb,mitmproxy,proxy,exposure,misconfig,unauth

http:
  - raw:
      - |
        GET /state.json HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(to_lower(header), "mitmproxy")'
          - 'contains_all(body, "\"version\":", "\"contentViews\":")'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"version":\s*"([0-9.]+)"'
# digest: 4a0a0047304502203fff797fba0f0aaab6ad11dd88a83071f8a19a7622c3a630c24ddd11df99cc0e022100c757efe23e98d2983c8db4f6751937502e8d5997a7caa250429acff444fd323e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mitmweb-unauth-mitmweb-unauthenticated-web-interface-access.yaml`](../../pocs/2026/2026_mitmweb-unauth-mitmweb-unauthenticated-web-interface-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mitmweb-unauth.yaml
