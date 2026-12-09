---
title: 'stripe-api-key: Stripe API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: stripe-api-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/stripe-api-key.yaml
biupoc_url: https://poc.biu.life/ti/fHmWXeLOmwOlXjPh8J6WAlgqkVY0wtWjeiPsjsVmyNIuY6Vnw86PKP2arEAodSeyutk
references:
- https://docs.stripe.com/keys
- https://support.stripe.com/questions/what-are-stripe-api-keys-and-how-to-find-them
- https://docs.stripe.com/cli/api_keys
- https://docs.stripe.com/api/authentication
- https://docs.stripe.com/keys-best-practices
- https://docs.stripe.com/keys/restricted-api-keys
- https://dashboard.stripe.com/apikeys
- https://support.stripe.com/questions/protecting-against-compromised-api-keys
- https://www.apideck.com/blog/how-to-get-your-stripe-api-key
- https://docs.themeisle.com/wp-full-pay/configuring-the-stripe-api-keys
---

# stripe-api-key: Stripe API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fHmWXeLOmwOlXjPh8J6WAlgqkVY0wtWjeiPsjsVmyNIuY6Vnw86PKP2arEAodSeyutk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：stripe-api-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: stripe-api-key

info:
  name: Stripe API Key
  author: gaurang
  severity: high
  tags: file,keys,token,stripe
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "(?i)stripe(.{0,20})?[sr]k_live_[0-9a-zA-Z]{24}"
# digest: 4b0a00483046022100f2a897c5115bcf7d359de1af9308d5a5d01e93f45eb7380db9965f9b6323bcfd0221009ff170c3f8971782e53939bfcffaaf4c508baaec38bbcb345050e745929614fa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stripe-api-key-stripe-api-key.yaml`](../../pocs/2025/2025_stripe-api-key-stripe-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/stripe-api-key.yaml
- https://docs.stripe.com/keys
- https://support.stripe.com/questions/what-are-stripe-api-keys-and-how-to-find-them
- https://docs.stripe.com/cli/api_keys
- https://docs.stripe.com/api/authentication
- https://docs.stripe.com/keys-best-practices
- https://docs.stripe.com/keys/restricted-api-keys
- https://dashboard.stripe.com/apikeys
- https://support.stripe.com/questions/protecting-against-compromised-api-keys
- https://www.apideck.com/blog/how-to-get-your-stripe-api-key
- https://docs.themeisle.com/wp-full-pay/configuring-the-stripe-api-keys
