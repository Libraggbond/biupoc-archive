---
title: 'shopify-takeover: shopify takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: shopify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/shopify-takeover.yaml
biupoc_url: https://poc.biu.life/ti/BalnMs09h_Xe_oD9ff6YYQd91uwR-DQxJfyqMyiycpSabvEWdP6QVqidESqM0hxQ6sja_e20kCnY
references:
- https://github.com/yuyudhn/ShopifyTakeover
- https://bolster.ai/blog/subdomain-hijacking-takeover
- https://krevetk0.medium.com/subdomain-takeover-with-shopify-heroku-and-something-more-6e9504da34a1
- https://infosecwriteups.com/how-i-was-able-to-takeover-3-shopify-subdomains-of-an-organization-867141854d37
- https://subdomainchecker.com/subdomain-takeover/shopify
- https://github.com/ping-0day/templates/blob/main/shopify-takeover.yaml
- https://haqtify.com/writeup/subdomain-takeover-via-shopify/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/46
- https://infosecwriteups.com/subdomain-takeover-on-open-itu-edu-via-shopify-6b83ea970f3d
- https://www.ophionsecurity.com/post/customer-account-takeover-in-shopify-stores
---

# shopify-takeover: shopify takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BalnMs09h_Xe_oD9ff6YYQd91uwR-DQxJfyqMyiycpSabvEWdP6QVqidESqM0hxQ6sja_e20kCnY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：shopify
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

shopify takeover was detected.

## PoC

```yaml
id: shopify-takeover

info:
  name: shopify takeover detection
  author: pdteam,philippedelteil,Imjust0
  severity: high
  description: shopify takeover was detected.
  reference:
    - https://medium.com/@thebuckhacker/how-to-do-55-000-subdomain-takeover-in-a-blink-of-an-eye-a94954c3fc75
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/32
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/46
    - https://hackerone.com/reports/1711890
  metadata:
    max-request: 1
  tags: takeover,hackerone,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - 'To finish setting up your new web address, go to your domain settings, click "Connect existing domain"'
          - "Sorry, this shop is currently unavailable."
          - "Sorry, this store is currently unavailable."
        condition: or

      - type: word
        words:
          - 'shop-not-found'

      - type: dsl
        dsl:
          - '!contains(host,"myshopify.com")'
          - '!contains(host,"shopify.com")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402203445e7cb1b2d9e497348ed405f9c365d88359ffa721f3a5c500cba6dfbcf2ab002207f15c793818baf170b089ea82095c9ad5b693c0768c870da5566d58dc2b22ccd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopify-takeover-shopify-takeover-detection.yaml`](../../pocs/2025/2025_shopify-takeover-shopify-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/shopify-takeover.yaml
- https://github.com/yuyudhn/ShopifyTakeover
- https://bolster.ai/blog/subdomain-hijacking-takeover
- https://krevetk0.medium.com/subdomain-takeover-with-shopify-heroku-and-something-more-6e9504da34a1
- https://infosecwriteups.com/how-i-was-able-to-takeover-3-shopify-subdomains-of-an-organization-867141854d37
- https://subdomainchecker.com/subdomain-takeover/shopify
- https://github.com/ping-0day/templates/blob/main/shopify-takeover.yaml
- https://haqtify.com/writeup/subdomain-takeover-via-shopify/
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/46
- https://infosecwriteups.com/subdomain-takeover-on-open-itu-edu-via-shopify-6b83ea970f3d
- https://www.ophionsecurity.com/post/customer-account-takeover-in-shopify-stores
