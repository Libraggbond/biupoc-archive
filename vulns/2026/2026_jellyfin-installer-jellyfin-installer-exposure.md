---
title: 'jellyfin-installer: Jellyfin - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: jellyfin
product: jellyfin
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jellyfin-installer.yaml
biupoc_url: https://poc.biu.life/ti/TxZ5Q2MpnNwb_y9w0jdR3xhOwkrHnS6Pnq5GlPgUdgDFyuM22DNrT41D6qN_elIwoBscypelhF25XWjB3g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jellyfin-installer.yaml
---

# jellyfin-installer: Jellyfin - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TxZ5Q2MpnNwb_y9w0jdR3xhOwkrHnS6Pnq5GlPgUdgDFyuM22DNrT41D6qN_elIwoBscypelhF25XWjB3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jellyfin
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

Jellyfin contains an installer exposure caused by the /Startup endpoints staying reachable without authentication until the startup wizard is completed, letting remote attackers set the administrator credentials and take full control of the server and its media libraries.

## PoC

```yaml
id: jellyfin-installer

info:
  name: Jellyfin - Installer Exposure
  author: s4e-io
  severity: high
  description: |
    Jellyfin contains an installer exposure caused by the /Startup endpoints staying reachable without authentication until the startup wizard is completed, letting remote attackers set the administrator credentials and take full control of the server and its media libraries.
  reference:
    - https://github.com/jellyfin/jellyfin
    - https://github.com/jellyfin/jellyfin/blob/v12.4/Jellyfin.Api/Controllers/StartupController.cs
    - https://github.com/jellyfin/jellyfin/blob/v12.4/Jellyfin.Api/Auth/FirstTimeSetupPolicy/FirstTimeSetupHandler.cs
  classification:
    cpe: cpe:2.3:a:jellyfin:jellyfin:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    verified: true
    vendor: jellyfin
    product: jellyfin
    shodan-query: http.title:"Jellyfin"
    fofa-query: title="Jellyfin"
  tags: misconfig,exposure,install,jellyfin

flow: http(1) && http(2)

http:
  - raw:
      - |
        GET /System/Info/Public HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'regex("\"ProductName\"\\s*:\\s*\"Jellyfin Server\"", body)'
          - 'regex("\"StartupWizardCompleted\"\\s*:\\s*false", body)'
          - 'contains(content_type, "json")'
          - 'status_code == 200'
        condition: and
        internal: true

    extractors:
      - type: json
        name: version
        internal: true
        json:
          - '.Version'

  - raw:
      - |
        GET /Startup/Configuration HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"UICulture\"", "\"MetadataCountryCode\"", "\"PreferredMetadataLanguage\"")'
          - 'contains(content_type, "json")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - version
# digest: 4a0a004730450220609e6b36cf8b62ed147165acacf066ddb7c09285df7084b7804ab403f3f76bb9022100d03912c48cd005f8a6b2466aca138730001a8f8fde8d11f187b7f3112c787cd0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_jellyfin-installer-jellyfin-installer-exposure.yaml`](../../pocs/2026/2026_jellyfin-installer-jellyfin-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/jellyfin-installer.yaml
