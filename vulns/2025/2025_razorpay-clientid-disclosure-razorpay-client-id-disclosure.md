---
title: 'razorpay-clientid-disclosure: Razorpay Client ID Disclosure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Razorpay Client
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/razorpay/razorpay-clientid-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/a_ErDXkBhNfZDsnloZq2BQpl-byok3gI788NoI9iA0vSRm4TdE6SQnRrKVdWmSNj8mg1tZaN0WcG_yrSADz33kQfrA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/razorpay/razorpay-clientid-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a0e542ce5882dfcbd1a00966058fc2ad8b25061b+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://razorpay.com/responsible-disclosure/
- https://stackoverflow.com/questions/71266415/how-to-keep-the-razorpay-id-secret-in-the-html-that-is-being-passed-as-a-context
- https://razorpay.com/docs/payments/dashboard/account-settings/api-keys/
---

# razorpay-clientid-disclosure: Razorpay Client ID Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a_ErDXkBhNfZDsnloZq2BQpl-byok3gI788NoI9iA0vSRm4TdE6SQnRrKVdWmSNj8mg1tZaN0WcG_yrSADz33kQfrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Razorpay Client
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Razorpay Client ID is exposed to external users.

## PoC

```yaml
id: razorpay-clientid-disclosure

info:
  name: Razorpay Client ID Disclosure
  author: Devang-Solanki
  severity: high
  description: Razorpay Client ID is exposed to external users.
  reference:
    - https://github.com/streaak/keyhacks#Razorpay-keys
    - https://docs.gitguardian.com/secrets-detection/detectors/specifics/razorpay_apikey
  metadata:
    max-request: 1
  tags: exposure,token,razorpay,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        regex:
          - "rzp_(live|test)_.{14}"
# digest: 4a0a00473045022014c9d639a604746aa4986039be7a88d4d2274c5ad7adce6437e2edaf4e132e70022100906e717aa58185baadac94c93c0b7aca4650d76f4cc7c7f04ef345881205571e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_razorpay-clientid-disclosure-razorpay-client-id-disclosure.yaml`](../../pocs/2025/2025_razorpay-clientid-disclosure-razorpay-client-id-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/razorpay/razorpay-clientid-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/razorpay/razorpay-clientid-disclosure.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a0e542ce5882dfcbd1a00966058fc2ad8b25061b+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://razorpay.com/responsible-disclosure/
- https://stackoverflow.com/questions/71266415/how-to-keep-the-razorpay-id-secret-in-the-html-that-is-being-passed-as-a-context
- https://razorpay.com/docs/payments/dashboard/account-settings/api-keys/
