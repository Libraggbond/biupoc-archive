---
title: 'sendgrid-api-key-file: Sendgrid API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Sendgrid
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/sendgrid-api.yaml
biupoc_url: https://poc.biu.life/ti/7MSLghp4a6Oopkt9BF1_To8OrED6t4oSTSM7S41myezuVSKUxDSn1zl0PSb3dyY2o-3Y_7-rcC9K3w
references:
- https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys
- https://www.twilio.com/docs/sendgrid/api-reference/api-keys/create-api-keys
- https://login.sendgrid.com/
- https://www.youtube.com/watch?v=Waty-a586hk
- https://stackoverflow.com/questions/64464111/sendgrid-authenticate-with-api-keys
- https://www.twilio.com/en-us/products/email-api
- https://www.gitguardian.com/remediation/sendgrid-api-key
- https://support.sendgrid.com/hc/en-us/articles/20950642998683-How-to-Send-a-Test-Email-via-SendGrid-API-using-Postman
- https://stackoverflow.com/questions/42030912/how-to-get-the-full-sendgrid-api-key
- https://docs.useparagon.com/automate/resources/integrations-catalog/sendgrid
- https://github.com/phongha/SendGrid-APIKey
- https://developer.transmitsecurity.com/guides/automated-workflows/integrations/builtin/credentials/sendgrid
- https://help.acst.com/en/ministryplatform/help-topics/platform/communications/sendgrid/create-an-api-key-for-sendgrid
- https://techlabs.blog/categories/guides/create-an-api-key-in-sendgrid-for-sending-smtp-email
---

# sendgrid-api-key-file: Sendgrid API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7MSLghp4a6Oopkt9BF1_To8OrED6t4oSTSM7S41myezuVSKUxDSn1zl0PSb3dyY2o-3Y_7-rcC9K3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Sendgrid
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: sendgrid-api-key-file

info:
  name: Sendgrid API Key
  author: gaurang
  severity: high
  tags: keys,file,token,sendgrid
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "SG\\.[a-zA-Z0-9]{22}\\.[a-zA-Z0-9]{43}"
# digest: 4a0a00473045022025f93edf44ac5af9a498850ea537810f3fc33e687e08a7f02b87757ad2cce7700221009ee22e9e179ed169d50e138e9619450a843b1a8c831eb163cd203ac5808f84f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sendgrid-api-key-file-sendgrid-api-key.yaml`](../../pocs/2025/2025_sendgrid-api-key-file-sendgrid-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/sendgrid-api.yaml
- https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys
- https://www.twilio.com/docs/sendgrid/api-reference/api-keys/create-api-keys
- https://login.sendgrid.com/
- https://www.youtube.com/watch?v=Waty-a586hk
- https://stackoverflow.com/questions/64464111/sendgrid-authenticate-with-api-keys
- https://www.twilio.com/en-us/products/email-api
- https://www.gitguardian.com/remediation/sendgrid-api-key
- https://support.sendgrid.com/hc/en-us/articles/20950642998683-How-to-Send-a-Test-Email-via-SendGrid-API-using-Postman
- https://stackoverflow.com/questions/42030912/how-to-get-the-full-sendgrid-api-key
- https://docs.useparagon.com/automate/resources/integrations-catalog/sendgrid
- https://github.com/phongha/SendGrid-APIKey
- https://developer.transmitsecurity.com/guides/automated-workflows/integrations/builtin/credentials/sendgrid
- https://help.acst.com/en/ministryplatform/help-topics/platform/communications/sendgrid/create-an-api-key-for-sendgrid
- https://techlabs.blog/categories/guides/create-an-api-key-in-sendgrid-for-sending-smtp-email
