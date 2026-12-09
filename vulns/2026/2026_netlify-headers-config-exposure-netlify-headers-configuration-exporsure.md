---
title: 'netlify-headers-config-exposure: Netlify Headers Configuration - Exporsure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Netlify
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/netlify-headers-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/wz6qFdpHKAmGcLd1dzDqX_0h18ljziSA98JpkOpmL-LM-WYBBB2yVDMrYH_eXaj3kFL8nN4TtxGJBicYUL6FEd2eLRA0AoEZ7uHw3xSfxR9hHuXC
references:
- https://pentest-tools.com/vulnerabilities-exploits/netlify-headers-configuration-exporsure_28601
- https://docs.netlify.com/manage/routing/headers/
- https://s4e.io/tools/netlify-headers-configuration-exporsure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://answers.netlify.com/t/security-focused-headers-for-netlify-sites-best-practices/27614
- https://www.netlify.com/blog/2021/12/31/serving-custom-http-headers/
---

# netlify-headers-config-exposure: Netlify Headers Configuration - Exporsure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wz6qFdpHKAmGcLd1dzDqX_0h18ljziSA98JpkOpmL-LM-WYBBB2yVDMrYH_eXaj3kFL8nN4TtxGJBicYUL6FEd2eLRA0AoEZ7uHw3xSfxR9hHuXC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Netlify
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected publicly accessible Netlify configuration files such as _headers, headers, or netlify.toml. Exposure of these files may disclose security header settings, routing rules, authentication mechanisms, or other sensitive deployment information.

## PoC

```yaml
id: netlify-headers-config-exposure

info:
  name: Netlify Headers Configuration - Exporsure
  author: theamanrawat
  severity: low
  description: |
    Detected publicly accessible Netlify configuration files such as _headers, headers, or netlify.toml. Exposure of these files may disclose security header settings, routing rules, authentication mechanisms, or other sensitive deployment information.
  reference:
    - https://docs.netlify.com/routing/headers/
    - https://docs.netlify.com/configure-builds/file-based-configuration/
  metadata:
    verified: true
    max-request: 3
    fofa-query: 'header="netlify"'
  tags: netlify,config,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_headers"
      - "{{BaseURL}}/headers"
      - "{{BaseURL}}/netlify.toml"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "[build]", "[[redirects]]") || contains_any(body, "X-Frame-Options", "X-XSS-Protection", "Content-Security-Policy", "X-Content-Type-Options", "Access-Control-Allow-Origin", "Strict-Transport-Security", "Cache-Control", "Basic-Auth")'
          - '!(contains(to_lower(body), "<html") || contains(body, "<!doctype") || contains(body, "page not found"))'
        condition: and
# digest: 4a0a00473045022051df5739e530b530aa87b4bdd1762286ff8400c3a7d9d3f1947c5a9e6076647f02210098f7d35e5167f74f136ce6107963d5b648cd3191fbfbd87bc45f155364234837:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_netlify-headers-config-exposure-netlify-headers-configuration-exporsure.yaml`](../../pocs/2026/2026_netlify-headers-config-exposure-netlify-headers-configuration-exporsure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/netlify-headers-config-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/netlify-headers-configuration-exporsure_28601
- https://docs.netlify.com/manage/routing/headers/
- https://s4e.io/tools/netlify-headers-configuration-exporsure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://answers.netlify.com/t/security-focused-headers-for-netlify-sites-best-practices/27614
- https://www.netlify.com/blog/2021/12/31/serving-custom-http-headers/
