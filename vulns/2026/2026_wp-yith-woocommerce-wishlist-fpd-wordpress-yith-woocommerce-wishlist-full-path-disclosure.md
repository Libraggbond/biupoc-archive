---
title: 'wp-yith-woocommerce-wishlist-fpd: WordPress YITH WooCommerce Wishlist - Full Path Disclosure'
cve: ''
severity: 低危
type: ''
vendor: yithemes
product: WordPress YITH WooCommerce Wishlist
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wp-yith-woocommerce-wishlist-fpd.yaml
biupoc_url: https://poc.biu.life/ti/PkoEqt80UX5_AkeQARSNvRLeW2no-C6Nu_N-2YUrfRWGcbu0z8QzBIzVW4UJ4PQ0zy94tlltwanp46uFeYnYPpfg_sK8LPl-Yr2FH-O7keRY5sVlxHUehZt94vNtV5ZHScRp9K_QXUs
references:
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-yith-woocommerce-wishlist-full-path-disclosure_28415
---

# wp-yith-woocommerce-wishlist-fpd: WordPress YITH WooCommerce Wishlist - Full Path Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PkoEqt80UX5_AkeQARSNvRLeW2no-C6Nu_N-2YUrfRWGcbu0z8QzBIzVW4UJ4PQ0zy94tlltwanp46uFeYnYPpfg_sK8LPl-Yr2FH-O7keRY5sVlxHUehZt94vNtV5ZHScRp9K_QXUs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：WordPress YITH WooCommerce Wishlist
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

WordPress YITH WooCommerce Wishlist plugin is vulnerable to full path disclosure via direct access to plugin files.

## PoC

```yaml
id: wp-yith-woocommerce-wishlist-fpd

info:
  name: WordPress YITH WooCommerce Wishlist - Full Path Disclosure
  author: ritikchaddha
  severity: low
  description: |
    WordPress YITH WooCommerce Wishlist plugin is vulnerable to full path disclosure via direct access to plugin files.
  reference:
    - https://wordpress.org/plugins/yith-woocommerce-wishlist/
  metadata:
    verified: true
    max-request: 3
    vendor: yithemes
    product: yith-woocommerce-wishlist
    framework: wordpress
    fofa-query: body="/wp-content/plugins/yith-woocommerce-wishlist/"
  tags: wp,wordpress,wp-plugin,fpd,yith,woocommerce,wishlist,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/plugins/yith-woocommerce-wishlist/includes/class-yith-wcwl.php"
      - "{{BaseURL}}/wp-content/plugins/yith-woocommerce-wishlist/includes/class-yith-wcwl-frontend.php"
      - "{{BaseURL}}/wp-content/plugins/yith-woocommerce-wishlist/includes/functions-yith-wcwl.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Fatal error"
          - "yith-woocommerce-wishlist"
          - "Uncaught Error:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c2443a726d19cf22b356a27e237cbe73c1ba592f3749c54c778239122587267a02202657314fab9fa24f195dc01599a92f285ab7e568a1edbb107a6ef43ad80fa3cd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wp-yith-woocommerce-wishlist-fpd-wordpress-yith-woocommerce-wishlist-full-path-disclosure.yaml`](../../pocs/2026/2026_wp-yith-woocommerce-wishlist-fpd-wordpress-yith-woocommerce-wishlist-full-path-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wordpress/wp-yith-woocommerce-wishlist-fpd.yaml
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-yith-woocommerce-wishlist-full-path-disclosure_28415
