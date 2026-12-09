---
title: 'wp-wpfront-scroll-top-fpd: WordPress WPFront Scroll Top - Full Path Disclosure'
cve: ''
severity: 低危
type: ''
vendor: wordpress
product: WordPress WPFront Scroll Top
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wp-wpfront-scroll-top-fpd.yaml
biupoc_url: https://poc.biu.life/ti/EQh1y5a4JpeJvadiujkUdXNaLo2K96Dl4wHJV0LbgHBbCcJ9grYlH15AUzx9kxCZW43MsONabN4Pkn2XoZypV_tQz4bFaabsmi5R2WlL1p58ispKURWcWEodNTVzJcs
references:
- https://cloud.projectdiscovery.io/?template=wp-wpfront-scroll-top-fpd
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wp-wpfront-scroll-top-fpd.yaml
- https://wpscan.com/plugin/wpfront-scroll-top/
- https://wordpress.org/plugins/wpfront-scroll-top/
---

# wp-wpfront-scroll-top-fpd: WordPress WPFront Scroll Top - Full Path Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EQh1y5a4JpeJvadiujkUdXNaLo2K96Dl4wHJV0LbgHBbCcJ9grYlH15AUzx9kxCZW43MsONabN4Pkn2XoZypV_tQz4bFaabsmi5R2WlL1p58ispKURWcWEodNTVzJcs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WordPress WPFront Scroll Top
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

WordPress Plugin WPFront Scroll Top plugin files are publicly accessible without ABSPATH protection, exposing sensitive server path information through PHP error messages when accessed directly.

## PoC

```yaml
id: wp-wpfront-scroll-top-fpd

info:
  name: WordPress WPFront Scroll Top - Full Path Disclosure
  author: DhiyaneshDk
  severity: low
  description: |
    WordPress Plugin WPFront Scroll Top plugin files are publicly accessible without ABSPATH protection, exposing sensitive server path information through PHP error messages when accessed directly.
  reference:
    - https://wordpress.org/plugins/wpfront-scroll-top/
  metadata:
    verified: true
    max-request: 1
    publicwww-query: "/plugins/wpfront-scroll-top"
  tags: wp,wordpress,wp-plugin,fpd,wpfront-scroll-top,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/wpfront-scroll-top/wpfront-scroll-top.php"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "Fatal error", "Uncaught Error") || contains_all(body, "Warning:","failed to open stream")'
          - 'contains(body, "wpfront-scroll-top")'
          - 'status_code == 200 || status_code == 500'
        condition: and
# digest: 4b0a004830460221009719f1099282512136e6d1f4df116bca0abaf06ce8cdc3167cf3930bd21682c7022100e8d51801efe979ccfadc844a4528d15abc9d2a07ef62094aa8f53b51d23f9ca0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wp-wpfront-scroll-top-fpd-wordpress-wpfront-scroll-top-full-path-disclosure.yaml`](../../pocs/2026/2026_wp-wpfront-scroll-top-fpd-wordpress-wpfront-scroll-top-full-path-disclosure.yaml)


## 参考链接

- https://cloud.projectdiscovery.io/?template=wp-wpfront-scroll-top-fpd
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wp-wpfront-scroll-top-fpd.yaml
- https://wpscan.com/plugin/wpfront-scroll-top/
- https://wordpress.org/plugins/wpfront-scroll-top/
