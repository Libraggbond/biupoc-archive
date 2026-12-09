---
title: 'mailgun-api-key: Mailgun API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Mailgun API Key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mailgun-api.yaml
biupoc_url: https://poc.biu.life/ti/kYyBdi9GYUJMLImB3NZvOWc5sAd45GTp1kPx8Gaj9HvuBww7FuwMyDXJFxIRH8hJ7Txk7g
references:
- https://help.mailgun.com/hc/en-us/articles/203380100-Where-can-I-find-my-API-keys-and-SMTP-credentials
- https://documentation.mailgun.com/docs/mailgun/user-manual/api-key-mgmt/rbac-mgmt
- https://help.mailgun.com/hc/en-us/articles/26016288026907-API-Key-Roles
- https://documentation.mailgun.com/docs/mailgun/api-reference/mg-auth
- https://www.mailgun.com/features/email-api/
- https://trufflesecurity.com/the-kitchen/how-do-i-find-the-owner-of-a-mailgun-api-key
- https://trevorfox.com/api-key-tester/mailgun
- https://docs.gravitysmtp.com/getting-a-mailgun-api-key/
- https://help.gohighlevel.com/support/solutions/articles/48000981682-mailgun-private-api-key-setup
- https://www.youtube.com/watch?v=bD0QE4DW-zg
---

# mailgun-api-key: Mailgun API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kYyBdi9GYUJMLImB3NZvOWc5sAd45GTp1kPx8Gaj9HvuBww7FuwMyDXJFxIRH8hJ7Txk7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Mailgun API Key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: mailgun-api-key

info:
  name: Mailgun API Key
  author: gaurang
  severity: high
  tags: file,keys,token,mailgun
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "key-[0-9a-zA-Z]{32}"
# digest: 4b0a00483046022100fd242ae23b5c516122f3b523bec084da906b78d16c62fa279a1fbe36c7451897022100aedb6369839bacd2db6bbe4acc27b5450bb2a71f24f572f1a8e7f09d31edab2b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mailgun-api-key-mailgun-api-key.yaml`](../../pocs/2025/2025_mailgun-api-key-mailgun-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mailgun-api.yaml
- https://help.mailgun.com/hc/en-us/articles/203380100-Where-can-I-find-my-API-keys-and-SMTP-credentials
- https://documentation.mailgun.com/docs/mailgun/user-manual/api-key-mgmt/rbac-mgmt
- https://help.mailgun.com/hc/en-us/articles/26016288026907-API-Key-Roles
- https://documentation.mailgun.com/docs/mailgun/api-reference/mg-auth
- https://www.mailgun.com/features/email-api/
- https://trufflesecurity.com/the-kitchen/how-do-i-find-the-owner-of-a-mailgun-api-key
- https://trevorfox.com/api-key-tester/mailgun
- https://docs.gravitysmtp.com/getting-a-mailgun-api-key/
- https://help.gohighlevel.com/support/solutions/articles/48000981682-mailgun-private-api-key-setup
- https://www.youtube.com/watch?v=bD0QE4DW-zg
