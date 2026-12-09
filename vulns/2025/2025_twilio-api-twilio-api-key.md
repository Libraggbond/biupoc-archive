---
title: 'twilio-api: Twilio API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Twilio API
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/twilio-api.yaml
biupoc_url: https://poc.biu.life/ti/7pPvfpYWGtkBRlo81yeE8tiHJYcKoLF1ajkHt2f5Bzvkcsu0L2mwBaPBENQDyg
references:
- https://www.twilio.com/docs/iam/api-keys
- https://www.twilio.com/docs/glossary/what-is-an-api-key
- https://help.twilio.com/articles/9318455807771-API-Keys-and-How-to-Change-Them
- https://www.twilio.com/docs/iam/credentials/api
- https://www.twilio.com/en-us/blog/better-twilio-authentication-csharp-twilio-api-keys
- https://www.twilio.com/docs/messaging/api
- https://www.twilio.com/docs/iam/api
- https://www.twilio.com/docs/iam/access-tokens
---

# twilio-api: Twilio API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7pPvfpYWGtkBRlo81yeE8tiHJYcKoLF1ajkHt2f5Bzvkcsu0L2mwBaPBENQDyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Twilio API
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: twilio-api

info:
  name: Twilio API Key
  author: gaurang
  severity: high
  tags: file,keys,token
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "(?i)twilio(.{0,20})?SK[0-9a-f]{32}"
# digest: 4a0a00473045022100ffe6022fda5afdec15222c8e66f822fed5a8804cca24a49f265d52d6213200870220647fca0e34785ee92ebc54f741fd89faf3bd7ed2627b49c7e0593a5aaf7bb24d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_twilio-api-twilio-api-key.yaml`](../../pocs/2025/2025_twilio-api-twilio-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/twilio-api.yaml
- https://www.twilio.com/docs/iam/api-keys
- https://www.twilio.com/docs/glossary/what-is-an-api-key
- https://help.twilio.com/articles/9318455807771-API-Keys-and-How-to-Change-Them
- https://www.twilio.com/docs/iam/credentials/api
- https://www.twilio.com/en-us/blog/better-twilio-authentication-csharp-twilio-api-keys
- https://www.twilio.com/docs/messaging/api
- https://www.twilio.com/docs/iam/api
- https://www.twilio.com/docs/iam/access-tokens
