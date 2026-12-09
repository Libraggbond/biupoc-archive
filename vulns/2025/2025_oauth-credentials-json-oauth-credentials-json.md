---
title: 'oauth-credentials-json: Oauth Credentials Json'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Oauth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/oauth-credentials-json.yaml
biupoc_url: https://poc.biu.life/ti/76paBMa2_esg24UZ6koMFEn0J72qDjoeyetzfeX7qAch_5HVDON95SvYypbeWCPXGMSfpm_fquyWjA
references:
- https://developers.google.com/identity/protocols/oauth2
- https://stackoverflow.com/questions/62504957/what-does-credentials-json-do-when-working-with-google-api
- https://developers.google.com/workspace/guides/create-credentials
- https://github.com/spatie/laravel-google-calendar/discussions/285
- https://docs.cloud.google.com/iam/docs/service-account-creds
- https://docs.gspread.org/en/v5.2.0/oauth2.html
- https://google-auth.readthedocs.io/en/latest/reference/google.oauth2.service_account.html
- https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/configure-google-oauth
- https://documentation.suse.com/cloudnative/rancher-manager/v2.13/en/rancher-admin/users/authn-and-authz/configure-google-oauth.html
- https://developers.freshworks.com/docs/app-sdk/v3.0/service_asset/advanced-interfaces/request-method/oauth-access-freshworks-resources/
- https://github.com/losorio35/module-api-google-zf2/blob/master/Apigoogle/oauth-credentials.json
---

# oauth-credentials-json: Oauth Credentials Json

> 数据来源：[BiuPoC](https://poc.biu.life/ti/76paBMa2_esg24UZ6koMFEn0J72qDjoeyetzfeX7qAch_5HVDON95SvYypbeWCPXGMSfpm_fquyWjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Oauth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Oauth Credentials file is exposed.

## PoC

```yaml
id: oauth-credentials-json

info:
  name: Oauth Credentials Json
  author: DhiyaneshDK
  severity: low
  description: Oauth Credentials file is exposed.
  metadata:
    verified: true
    max-request: 1
    google-query: intitle:"index of" "oauth-credentials.json"
  tags: exposure,oauth,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/oauth-credentials.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"client_id":'
          - '"client_secret":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c5559efbf3862ed0200e4b341f28192993118e4d61b3bb4754350a4a741e23b302200da8978614b23f50f8327c6513fd72bed7af01ed2baaab452d52bbc6160845eb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_oauth-credentials-json-oauth-credentials-json.yaml`](../../pocs/2025/2025_oauth-credentials-json-oauth-credentials-json.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/oauth-credentials-json.yaml
- https://developers.google.com/identity/protocols/oauth2
- https://stackoverflow.com/questions/62504957/what-does-credentials-json-do-when-working-with-google-api
- https://developers.google.com/workspace/guides/create-credentials
- https://github.com/spatie/laravel-google-calendar/discussions/285
- https://docs.cloud.google.com/iam/docs/service-account-creds
- https://docs.gspread.org/en/v5.2.0/oauth2.html
- https://google-auth.readthedocs.io/en/latest/reference/google.oauth2.service_account.html
- https://ranchermanager.docs.rancher.com/how-to-guides/new-user-guides/authentication-permissions-and-global-configuration/authentication-config/configure-google-oauth
- https://documentation.suse.com/cloudnative/rancher-manager/v2.13/en/rancher-admin/users/authn-and-authz/configure-google-oauth.html
- https://developers.freshworks.com/docs/app-sdk/v3.0/service_asset/advanced-interfaces/request-method/oauth-access-freshworks-resources/
- https://github.com/losorio35/module-api-google-zf2/blob/master/Apigoogle/oauth-credentials.json
