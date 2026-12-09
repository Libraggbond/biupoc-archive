---
title: 'shopify-shared-secret-key: Shopify Shared Secret'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Shopify Shared Secret
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-shared-secret-key.yaml
biupoc_url: https://poc.biu.life/ti/LvfxYo7-CAUPz68_wvlR6aa2kGzctvUykPcZpaNfNXun-YpR6G2Qi-mq2BDi-MsqHg7yt3XcLwvloIw_oA
references:
- https://community.shopify.com/t/where-do-i-find-shared-secret-for-app-proxies/176167
- https://shopify.dev/docs/apps/build/authentication-authorization/client-secrets
- https://community.shopify.com/t/what-is-the-shared-secret-key-for-hmac-verification-in-app-setup/168395
- https://community.shopify.com/t/how-to-access-api-key-and-secret-for-shopify-shopify-api/296234
- https://shopify.dev/changelog/app-secret-key-length-has-increased
- https://www.shopify.com/blog/api-key-explained
- https://community.shopify.com/t/where-can-i-find-the-shared-secret-for-my-mail-subscription-service/114001
---

# shopify-shared-secret-key: Shopify Shared Secret

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LvfxYo7-CAUPz68_wvlR6aa2kGzctvUykPcZpaNfNXun-YpR6G2Qi-mq2BDi-MsqHg7yt3XcLwvloIw_oA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Shopify Shared Secret
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: shopify-shared-secret-key

info:
  name: Shopify Shared Secret
  author: gaurang
  severity: high
  tags: file,keys,token

file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "shpss_[a-fA-F0-9]{32}"
# digest: 4a0a00473045022100b39438c1f9332d2a33a6af8e70111584fc72c99c99ec2f92240cbc52ef6cedfc0220121042c93903cc059771d3907c6580977dae5cca8de1d6ece8cb2b303c4c9595:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopify-shared-secret-key-shopify-shared-secret.yaml`](../../pocs/2025/2025_shopify-shared-secret-key-shopify-shared-secret.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/shopify-shared-secret-key.yaml
- https://community.shopify.com/t/where-do-i-find-shared-secret-for-app-proxies/176167
- https://shopify.dev/docs/apps/build/authentication-authorization/client-secrets
- https://community.shopify.com/t/what-is-the-shared-secret-key-for-hmac-verification-in-app-setup/168395
- https://community.shopify.com/t/how-to-access-api-key-and-secret-for-shopify-shopify-api/296234
- https://shopify.dev/changelog/app-secret-key-length-has-increased
- https://www.shopify.com/blog/api-key-explained
- https://community.shopify.com/t/where-can-i-find-the-shared-secret-for-my-mail-subscription-service/114001
