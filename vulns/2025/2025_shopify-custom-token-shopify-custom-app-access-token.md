---
title: 'shopify-custom-token: Shopify Custom App Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Shopify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-custom-token.yaml
biupoc_url: https://poc.biu.life/ti/ZbtbGQRqGM8Z6UXd-7Uz_IiNfhkHDeH8tR_wmMFNQ7Vl7ROwYU6u_M7lCysZN9GvI6GHtWlhF7rAFFX2YVoWS7-5OA
references:
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://help.storychief.io/en/articles/6723564-getting-an-api-access-token-from-your-shopify-store
- https://shopify.dev/docs/api/shopify-app-react-router/latest/guide-custom-apps
- https://www.shopify.com/partners/blog/17056443-how-to-generate-a-shopify-api-token
- https://github.com/optiv/mobile-nuclei-templates/blob/main/Keys/Shopify-custom-token.yaml
- https://help.novamodule.com/hc/en-us/articles/9712665851799-Generate-Shopify-API-Access-Tokens-Using-a-Custom-App
---

# shopify-custom-token: Shopify Custom App Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZbtbGQRqGM8Z6UXd-7Uz_IiNfhkHDeH8tR_wmMFNQ7Vl7ROwYU6u_M7lCysZN9GvI6GHtWlhF7rAFFX2YVoWS7-5OA) ｜ 归档时间：2026-12-09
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
id: shopify-custom-token

info:
  name: Shopify Custom App Access Token
  author: gaurang
  severity: high
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "shpca_[a-fA-F0-9]{32}"
# digest: 4a0a00473045022016a7f01e97e51ee648fc4dbfbf7cf33187ed94b17edd120268ca4991bce6b286022100d66b3de44799bcd6c6303a763b1b8054e9854e5581be81678e91567c42f50e71:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopify-custom-token-shopify-custom-app-access-token.yaml`](../../pocs/2025/2025_shopify-custom-token-shopify-custom-app-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-custom-token.yaml
- https://shopify.dev/docs/apps/build/authentication-authorization/access-tokens/generate-app-access-tokens-admin
- https://community.shopify.com/t/custom-app-find-admin-api-access-token/575641
- https://community.shopify.com/t/how-to-get-shopify-access-token-sent-to-dev-dashboard/573988
- https://help.storychief.io/en/articles/6723564-getting-an-api-access-token-from-your-shopify-store
- https://shopify.dev/docs/api/shopify-app-react-router/latest/guide-custom-apps
- https://www.shopify.com/partners/blog/17056443-how-to-generate-a-shopify-api-token
- https://github.com/optiv/mobile-nuclei-templates/blob/main/Keys/Shopify-custom-token.yaml
- https://help.novamodule.com/hc/en-us/articles/9712665851799-Generate-Shopify-API-Access-Tokens-Using-a-Custom-App
