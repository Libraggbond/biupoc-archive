---
title: 'wp-mstore-plugin-listing: Wordpress Plugin MStore API'
cve: ''
severity: 低危
type: ''
vendor: inspireui
product: wp mstore plugin listing
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-mstore-plugin-listing.yaml
biupoc_url: https://poc.biu.life/ti/SAslsNWDneGpNwdx2cN_h7r7lbKLNmzbEeP2bWG1TQOLT7QNL8W0YjdSCMOh4lceJo5pSEypNfoQLka2wW5QhNZe4qltGoWu
references:
- https://wordpress.org/plugins/mstore-api/
- https://docs.fluxbuilder.com/wordpress-api/
- https://docs.fluxbuilder.com/listing-api/
- https://docs.fluxbuilder.com/woocommerce-api/
- https://support.inspireui.com/help-center/categories/18/mstore
- https://github.com/inspireui/mstore-api
- https://wordpress.org/support/plugin/mstore-api/
- https://wphive.com/plugins/mstore-api/
- https://products.inspireui.com/fluxstore-woocommerce/supported-plugins/
- https://www.youtube.com/watch?v=C-2lILD9-q8
---

# wp-mstore-plugin-listing: Wordpress Plugin MStore API

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SAslsNWDneGpNwdx2cN_h7r7lbKLNmzbEeP2bWG1TQOLT7QNL8W0YjdSCMOh4lceJo5pSEypNfoQLka2wW5QhNZe4qltGoWu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：wp mstore plugin listing
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for sensitive directories present in the mstore-api plugin.

## PoC

```yaml
id: wp-mstore-plugin-listing

info:
  name: Wordpress Plugin MStore API
  author: pussycat0x
  severity: low
  description: Searches for sensitive directories present in the mstore-api plugin.
  classification:
    cpe: cpe:2.3:a:inspireui:mstore_api:*:*:*:*:wordpress:*:*:*
  metadata:
    max-request: 1
    vendor: inspireui
    product: mstore_api
    google-query: inurl:/wp-content/plugins/mstore-api/
  tags: wordpress,listing,wp-plugin,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/mstore-api/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of"
          - "/wp-content/plugins/mstore-api"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a0048304602210085204ed2743770e0a160fcc163a5d9af319e7615431987fbb8d49b7842a07620022100b40c30c930f2be5c1fc78c23bd897b5a3f67e123d88ab39d067a5df48a78d559:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wp-mstore-plugin-listing-wordpress-plugin-mstore-api.yaml`](../../pocs/2025/2025_wp-mstore-plugin-listing-wordpress-plugin-mstore-api.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wp-mstore-plugin-listing.yaml
- https://wordpress.org/plugins/mstore-api/
- https://docs.fluxbuilder.com/wordpress-api/
- https://docs.fluxbuilder.com/listing-api/
- https://docs.fluxbuilder.com/woocommerce-api/
- https://support.inspireui.com/help-center/categories/18/mstore
- https://github.com/inspireui/mstore-api
- https://wordpress.org/support/plugin/mstore-api/
- https://wphive.com/plugins/mstore-api/
- https://products.inspireui.com/fluxstore-woocommerce/supported-plugins/
- https://www.youtube.com/watch?v=C-2lILD9-q8
