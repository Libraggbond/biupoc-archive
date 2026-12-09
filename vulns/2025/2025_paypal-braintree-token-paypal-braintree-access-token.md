---
title: 'paypal-braintree-token: Paypal Braintree Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Paypal Braintree
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/paypal-braintree-token.yaml
biupoc_url: https://poc.biu.life/ti/NlorqcIM7mRB882r6r6-8qfYihmKqYZlB9cdgJBVgtidU1VJ-6gHTC_9Q3XUF1XqaVoddIOp24fQJQLio2Rc2To
references:
- https://developer.paypal.com/braintree/docs/guides/extend/oauth/access-tokens/ruby/
- https://developer.paypal.com/braintree/docs/guides/authorization/client-token
- https://stackoverflow.com/questions/59095806/paypal-braintree-integration-what-is-the-access-token
- https://developer.paypal.com/braintree/docs/guides/authorization/tokenization-key/javascript/v3/
- https://developer.paypal.com/braintree/docs/guides/braintree-auth/oauth-flow/dotnet
- https://developer.paypal.com/braintree/docs/guides/braintree-auth/merchant-api/node/
- https://developer.paypal.com/braintree/docs/guides/authorization/overview
- https://orca.security/resources/blog/sensitive-data-found-paypal-braintree-access-token/
- https://s4e.io/tools/paypal-braintree-access-token-exposure-detection-scanner
---

# paypal-braintree-token: Paypal Braintree Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NlorqcIM7mRB882r6r6-8qfYihmKqYZlB9cdgJBVgtidU1VJ-6gHTC_9Q3XUF1XqaVoddIOp24fQJQLio2Rc2To) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Paypal Braintree
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: paypal-braintree-token

info:
  name: Paypal Braintree Access Token
  author: gaurang
  severity: high
  tags: file,keys,token,paypal
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "access_token\\$production\\$[0-9a-z]{16}\\$[0-9a-f]{32}"
# digest: 4a0a00473045022100bf71d05c254ed156a1e97bd0284f7cc4592c00196d93b90d9de645dae6ee99fb02205aa158e25b2df26ae3aac75709c36089ba1af578a5c01146813c6f2661ace701:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_paypal-braintree-token-paypal-braintree-access-token.yaml`](../../pocs/2025/2025_paypal-braintree-token-paypal-braintree-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/paypal-braintree-token.yaml
- https://developer.paypal.com/braintree/docs/guides/extend/oauth/access-tokens/ruby/
- https://developer.paypal.com/braintree/docs/guides/authorization/client-token
- https://stackoverflow.com/questions/59095806/paypal-braintree-integration-what-is-the-access-token
- https://developer.paypal.com/braintree/docs/guides/authorization/tokenization-key/javascript/v3/
- https://developer.paypal.com/braintree/docs/guides/braintree-auth/oauth-flow/dotnet
- https://developer.paypal.com/braintree/docs/guides/braintree-auth/merchant-api/node/
- https://developer.paypal.com/braintree/docs/guides/authorization/overview
- https://orca.security/resources/blog/sensitive-data-found-paypal-braintree-access-token/
- https://s4e.io/tools/paypal-braintree-access-token-exposure-detection-scanner
