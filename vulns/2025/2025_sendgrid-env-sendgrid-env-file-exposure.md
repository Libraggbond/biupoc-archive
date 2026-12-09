---
title: 'sendgrid-env: SendGrid Env File Exposure'
cve: ''
severity: 中危
type: ''
vendor: sendgrid
product: sendgrid-env
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sendgrid-env.yaml
biupoc_url: https://poc.biu.life/ti/Z6Xz_IJqNkHqsPDRpslEmEvV6EElVca-WV45ZR5xVPkUfEEsCd8kFWoBcpjTovOJflAmNgtspuUw4feKvg
references:
- https://stackoverflow.com/questions/71330025/how-do-i-implement-sendgrid-env-file
- https://laracasts.com/discuss/channels/general-discussion/leaked-env-file
- https://www.twilio.com/en-us/blog/developers/tutorials/product/using-twilio-sendgrid-to-send-emails-from-python-flask-applications
- https://www.npmjs.com/@sendgrid/mail
- https://www.twilio.com/docs/sendgrid/concepts/security/secure-account
- https://github.com/sendgrid/sendgrid-go/blob/master/README.md
- https://www.pythonanywhere.com/forums/topic/27645/
- https://cofense.com/blog/phishing-in-the-cloud-sendgrid-campaign-exploits-account-security
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/sensitive-data-exposure-sendgrid-api-key
- https://www.reddit.com/r/SendGrid/comments/1ct9qaj/api_key_leaked/
---

# sendgrid-env: SendGrid Env File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z6Xz_IJqNkHqsPDRpslEmEvV6EElVca-WV45ZR5xVPkUfEEsCd8kFWoBcpjTovOJflAmNgtspuUw4feKvg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：sendgrid-env
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SendGrid file is exposed containing environment variables.

## PoC

```yaml
id: sendgrid-env

info:
  name: SendGrid Env File Exposure
  author: DhiyaneshDk
  severity: medium
  description: SendGrid file is exposed containing environment variables.
  classification:
    cpe: cpe:2.3:a:sendgrid:sendgrid:*:*:*:*:wordpress:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: sendgrid
    product: sendgrid
    shodan-query: html:"sendgrid.env"
  tags: exposure,sendgrid,key,api,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sendgrid.env"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - 'SG\.[a-zA-Z0-9-_]{22}\.[a-zA-Z0-9_-]{43}'

      - type: status
        status:
          - 429
        negative: true
# digest: 490a00463044022036cc80e7d4c95b13513271ed60e4f3c99703a106aed68c57fb5d8b5c3ed23da10220285eef9376da83e5bee96bd8fcd04cadce21e305d82bebfcc977b402fbc5bd3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sendgrid-env-sendgrid-env-file-exposure.yaml`](../../pocs/2025/2025_sendgrid-env-sendgrid-env-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sendgrid-env.yaml
- https://stackoverflow.com/questions/71330025/how-do-i-implement-sendgrid-env-file
- https://laracasts.com/discuss/channels/general-discussion/leaked-env-file
- https://www.twilio.com/en-us/blog/developers/tutorials/product/using-twilio-sendgrid-to-send-emails-from-python-flask-applications
- https://www.npmjs.com/@sendgrid/mail
- https://www.twilio.com/docs/sendgrid/concepts/security/secure-account
- https://github.com/sendgrid/sendgrid-go/blob/master/README.md
- https://www.pythonanywhere.com/forums/topic/27645/
- https://cofense.com/blog/phishing-in-the-cloud-sendgrid-campaign-exploits-account-security
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/sensitive-data-exposure-sendgrid-api-key
- https://www.reddit.com/r/SendGrid/comments/1ct9qaj/api_key_leaked/
