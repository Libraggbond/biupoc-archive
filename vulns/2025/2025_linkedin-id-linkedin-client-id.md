---
title: 'linkedin-id: Linkedin Client ID'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Linkedin Client ID
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/linkedin-id.yaml
biupoc_url: https://poc.biu.life/ti/5dkZ4eXM2QQIhbF8pJmY_SCO4oCDqXKcY8zf4YDRptahpKEakvFJW1T8OwFq7nXwXA
references:
- https://developer.linkedin.com/
- https://developer.linkedin.com/support/faq
- https://www.knowband.com/blog/user-manual/get-linkedin-api-key-app-secret-key-details/
- https://learn.microsoft.com/en-us/linkedin/shared/authentication/client-credentials-flow
- https://www.linkedin.com/developers/apps
- https://forum.uipath.com/t/how-can-i-get-client-id-and-client-secret-for-linkedin-integration-service/748597
- https://techdocs.akamai.com/identity-cloud/docs/the-linkedin-oauth-20-social-login-configuration-guide
- https://www.xano.com/learn/setting-up-linkedin-oauth-xano-marketplace/
- https://docs.n8n.io/integrations/builtin/credentials/linkedin/
- https://stackoverflow.com/questions/39080337/difference-between-client-id-and-client-secret-in-linkedin-application
---

# linkedin-id: Linkedin Client ID

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5dkZ4eXM2QQIhbF8pJmY_SCO4oCDqXKcY8zf4YDRptahpKEakvFJW1T8OwFq7nXwXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Linkedin Client ID
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: linkedin-id

info:
  name: Linkedin Client ID
  author: gaurang
  severity: low
  tags: file,keys,token,linkedin
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "(?i)linkedin(.{0,20})?(?-i)[0-9a-z]{12}"
# digest: 490a00463044022059835992c5ee87ad6d29b9bd657727bf0747250cd74bc1e3cc8f2ff15de7afa0022073953c688af5b12bfcc0dfb8a115aef8757a12698ca64ed7eea8eb0bfb611a3a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_linkedin-id-linkedin-client-id.yaml`](../../pocs/2025/2025_linkedin-id-linkedin-client-id.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/linkedin-id.yaml
- https://developer.linkedin.com/
- https://developer.linkedin.com/support/faq
- https://www.knowband.com/blog/user-manual/get-linkedin-api-key-app-secret-key-details/
- https://learn.microsoft.com/en-us/linkedin/shared/authentication/client-credentials-flow
- https://www.linkedin.com/developers/apps
- https://forum.uipath.com/t/how-can-i-get-client-id-and-client-secret-for-linkedin-integration-service/748597
- https://techdocs.akamai.com/identity-cloud/docs/the-linkedin-oauth-20-social-login-configuration-guide
- https://www.xano.com/learn/setting-up-linkedin-oauth-xano-marketplace/
- https://docs.n8n.io/integrations/builtin/credentials/linkedin/
- https://stackoverflow.com/questions/39080337/difference-between-client-id-and-client-secret-in-linkedin-application
