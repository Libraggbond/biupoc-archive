---
title: 'shopify-private-token: Shopify Private App Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Shopify Private App
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-private-token.yaml
biupoc_url: https://poc.biu.life/ti/FXLbyu0WKwy-ZTQF-DB7fFt8vkDJ99FDa5rHe7r3Eyg0msmatkHQXs_ArdjMFThnyEHRZCZPRA05rOgQLYMJk-Apluo
references:
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://shopify.dev/docs/api/usage/authentication
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://shopify.dev/docs/storefronts/headless/building-with-the-storefront-api/getting-started
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/shopify_private_app_token
- https://www.hulkapps.com/blogs/shopify-hub/the-ultimate-guide-to-obtaining-a-shopify-access-token-for-developers
- https://www.smackcoders.com/blog/shopify-access-token-changes.html
---

# shopify-private-token: Shopify Private App Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FXLbyu0WKwy-ZTQF-DB7fFt8vkDJ99FDa5rHe7r3Eyg0msmatkHQXs_ArdjMFThnyEHRZCZPRA05rOgQLYMJk-Apluo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Shopify Private App
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: shopify-private-token

info:
  name: Shopify Private App Access Token
  author: gaurang
  severity: high
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "shppa_[a-fA-F0-9]{32}"
# digest: 4a0a0047304502201288df1deddf294b6982985e3db033377bb18c77cb773eeaf469e7b98dbeb6fa022100e49d05215358572ebf79753729390cfd0045c068b8432ef8b996733015b88ffc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopify-private-token-shopify-private-app-access-token.yaml`](../../pocs/2025/2025_shopify-private-token-shopify-private-app-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-private-token.yaml
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://shopify.dev/docs/api/usage/authentication
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://shopify.dev/docs/storefronts/headless/building-with-the-storefront-api/getting-started
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/shopify_private_app_token
- https://www.hulkapps.com/blogs/shopify-hub/the-ultimate-guide-to-obtaining-a-shopify-access-token-for-developers
- https://www.smackcoders.com/blog/shopify-access-token-changes.html
