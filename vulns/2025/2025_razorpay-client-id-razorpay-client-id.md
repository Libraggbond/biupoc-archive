---
title: 'razorpay-client-id: Razorpay Client ID'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Razorpay Client ID
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/razorpay-client-id.yaml
biupoc_url: https://poc.biu.life/ti/6T2ukBPpbr886eRFFypVU0oPn2RLhpuqXHA0JXe4s_qjpikr6Ifwt35aoytyZsGpZ1mfXoU
references:
- https://razorpay.com/docs/payments/dashboard/account-settings/api-keys/
- https://www.youtube.com/watch?v=vcTsQLWfF6I
- https://razorpay.com/docs/api/authentication/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/razorpay_apikey
- https://help.mooninvoice.com/hc/en-us/articles/46028212325529-How-do-I-get-my-Razorpay-Online-ID-and-Secret-Key
- https://bloomings.in/razorpay-key-id-vs-merchant-id-complete-setup-guide/
- https://s4e.io/tools/razorpay-token-exposure-detection-scanner
- https://docs.magicproject.ai/razorpay-payment-setup/
- https://github.com/projectdiscovery/nuclei-templates
- https://serveravatar.com/docs/add-on/self-hosted/integrations/payments/
- https://stackoverflow.com/questions/78039252/razorpay-authentication-failed-issue-in-the-webview
- https://github.com/imdurgadas/serverless-payment-razorpay
---

# razorpay-client-id: Razorpay Client ID

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6T2ukBPpbr886eRFFypVU0oPn2RLhpuqXHA0JXe4s_qjpikr6Ifwt35aoytyZsGpZ1mfXoU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Razorpay Client ID
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: razorpay-client-id

info:
  name: Razorpay Client ID
  author: Devang-Solanki
  severity: high
  reference:
    - https://github.com/streaak/keyhacks#Razorpay-keys
    - https://docs.gitguardian.com/secrets-detection/detectors/specifics/razorpay_apikey
  tags: file,keys,token,razorpay
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "rzp_(live|test)_.{14}"
# digest: 490a00463044022021902ed12bf1639cf234d80e4b0d8821e49f58c3d064c6e3f4b9d7b4207314d6022049c0fb518fe8fe6a4e7ccc1bbb9dd05bdbad503562a6a5ee4faaff3c0d2348b5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_razorpay-client-id-razorpay-client-id.yaml`](../../pocs/2025/2025_razorpay-client-id-razorpay-client-id.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/razorpay-client-id.yaml
- https://razorpay.com/docs/payments/dashboard/account-settings/api-keys/
- https://www.youtube.com/watch?v=vcTsQLWfF6I
- https://razorpay.com/docs/api/authentication/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/razorpay_apikey
- https://help.mooninvoice.com/hc/en-us/articles/46028212325529-How-do-I-get-my-Razorpay-Online-ID-and-Secret-Key
- https://bloomings.in/razorpay-key-id-vs-merchant-id-complete-setup-guide/
- https://s4e.io/tools/razorpay-token-exposure-detection-scanner
- https://docs.magicproject.ai/razorpay-payment-setup/
- https://github.com/projectdiscovery/nuclei-templates
- https://serveravatar.com/docs/add-on/self-hosted/integrations/payments/
- https://stackoverflow.com/questions/78039252/razorpay-authentication-failed-issue-in-the-webview
- https://github.com/imdurgadas/serverless-payment-razorpay
