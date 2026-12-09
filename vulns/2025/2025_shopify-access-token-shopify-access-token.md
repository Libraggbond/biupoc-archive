---
title: 'shopify-access-token: Shopify Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Shopify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-token.yaml
biupoc_url: https://poc.biu.life/ti/kv4wd0CsBu2HGrH9XWQE6bqTbXh5rpLHOIpLLP91fKu-Pl0K59h9oHs68p20swt6rlFh0hV8W-Q
references:
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://www.shopify.com/partners/blog/17056443-how-to-generate-a-shopify-api-token
- https://shopify.dev/docs/api/usage/authentication
- https://afosto.com/docs/apps/shopify/shopify-api-access-token/
- https://help.storychief.io/en/articles/6723564-getting-an-api-access-token-from-your-shopify-store
- https://www.youtube.com/watch?v=8dymQjcylv8
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
---

# shopify-access-token: Shopify Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kv4wd0CsBu2HGrH9XWQE6bqTbXh5rpLHOIpLLP91fKu-Pl0K59h9oHs68p20swt6rlFh0hV8W-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Shopify
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: shopify-access-token

info:
  name: Shopify Access Token
  author: gaurang
  severity: high
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "shpat_[a-fA-F0-9]{32}"
# digest: 4a0a0047304502202cb4b4a8cf51c28dc7d873ff60e787dc97772a258ba099ce6d110ee0d121da11022100ab9c0e2f9337708adc36e8098a38f7fb4572f0ab0219497ac74756aae110d1c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopify-access-token-shopify-access-token.yaml`](../../pocs/2025/2025_shopify-access-token-shopify-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-token.yaml
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://www.shopify.com/partners/blog/17056443-how-to-generate-a-shopify-api-token
- https://shopify.dev/docs/api/usage/authentication
- https://afosto.com/docs/apps/shopify/shopify-api-access-token/
- https://help.storychief.io/en/articles/6723564-getting-an-api-access-token-from-your-shopify-store
- https://www.youtube.com/watch?v=8dymQjcylv8
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
