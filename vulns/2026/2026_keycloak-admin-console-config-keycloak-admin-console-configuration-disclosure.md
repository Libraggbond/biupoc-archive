---
title: 'keycloak-admin-console-config: Keycloak Admin Console Configuration Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Keycloak Admin Console Config
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/keycloak-admin-console-config.yaml
biupoc_url: https://poc.biu.life/ti/NgbMt5TwaTUrhWtxif7xgzD9nRFH-ciyciejakocqtPt2wzdhjVlhqIzfW4B0BUu_oLmVWCC-XndS-epqto6aDGFPO523LNFVCt6VmeLWQPL8dY
references:
- https://pentest-tools.com/vulnerabilities-exploits/keycloak-admin-console-configuration-disclosure_28482
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/keycloak-admin-console-config.yaml
- https://s4e.io/tools/keycloak-admin-console-configuration-disclosure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/keycloak-admin-console-config.yaml
---

# keycloak-admin-console-config: Keycloak Admin Console Configuration Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NgbMt5TwaTUrhWtxif7xgzD9nRFH-ciyciejakocqtPt2wzdhjVlhqIzfW4B0BUu_oLmVWCC-XndS-epqto6aDGFPO523LNFVCt6VmeLWQPL8dY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Keycloak Admin Console Config
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Keycloak admin console configuration was exposing realm name, client ID, SSL requirements, and authentication server URL enabling reconnaissance and targeted authentication attacks.

## PoC

```yaml
id: keycloak-admin-console-config

info:
  name: Keycloak Admin Console Configuration Disclosure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Keycloak admin console configuration was exposing realm name, client ID, SSL requirements, and authentication server URL enabling reconnaissance and targeted authentication attacks.
  reference:
    - https://www.keycloak.org/docs/latest/server_admin/index.html
    - https://www.keycloak.org/docs/latest/securing_apps/index.html
  metadata:
    verified: true
    max-request: 4
    shodan-query: app:"Keycloak"
  tags: keycloak,config,exposure,disclosure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin/master/console/config"
      - "{{BaseURL}}/admin/main/console/config"
      - "{{BaseURL}}/auth/admin/master/console/config"
      - "{{BaseURL}}/auth/admin/main/console/config"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"realm":'
          - '"resource":'
          - '"auth-server-url":'
        condition: and

      - type: word
        part: content_type
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100cad3ca53655112b2211ee5375e81f53a9d3d448d9761d51ac194581986de00e2022100c7ff6ca8abcd680a5ad3e85271a69d4416f30075501cb97c6edd2b11faa211ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_keycloak-admin-console-config-keycloak-admin-console-configuration-disclosure.yaml`](../../pocs/2026/2026_keycloak-admin-console-config-keycloak-admin-console-configuration-disclosure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/keycloak-admin-console-configuration-disclosure_28482
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/keycloak-admin-console-config.yaml
- https://s4e.io/tools/keycloak-admin-console-configuration-disclosure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/keycloak-admin-console-config.yaml
