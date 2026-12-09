---
title: 'aspnet-launchsettings-exposure: ASP.NET Launch Settings - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: aspnet launchsettings
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/aspnet-launchsettings-exposure.yaml
biupoc_url: https://poc.biu.life/ti/oqbyqgqd5-dkE8Ad9KMNYgV97JQxBkHy7F08gKJLF8jMNglU6vvrTVYTOn-YwnjwlnmFCuFmGJAnpzaxaeJSfvA0bMJhjaXy_6GGwMw
references:
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-launch-settings-exposure_28633
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/a4073d5e5c1f641aba2bd96b1eddb70c5a534196
- https://s4e.io/tools/aspnet-launch-settings-exposure-detection-scanner
---

# aspnet-launchsettings-exposure: ASP.NET Launch Settings - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oqbyqgqd5-dkE8Ad9KMNYgV97JQxBkHy7F08gKJLF8jMNglU6vvrTVYTOn-YwnjwlnmFCuFmGJAnpzaxaeJSfvA0bMJhjaXy_6GGwMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：aspnet launchsettings
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed launchSettings.json files in ASP.NET Core applications. This file contains environment variables and launch configurations that may leak sensitive information.

## PoC

```yaml
id: aspnet-launchsettings-exposure

info:
  name: ASP.NET Launch Settings - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detected exposed launchSettings.json files in ASP.NET Core applications. This file contains environment variables and launch configurations that may leak sensitive information.
  reference:
    - https://learn.microsoft.com/en-us/aspnet/core/fundamentals/environments
  tags: aspnet,config,exposure,json,dotnet,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Properties/launchSettings.json"
      - "{{BaseURL}}/launchSettings.json"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "profiles"
          - "iisSettings"
          - "commandName"
          - "launchBrowser"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100effc25ec1f404c91a3d90a64208c7e57dc0e75383cbb79795bcfb50678fb997a022100b5d3d9cedf7eaada7cbb553b06f74dc26e5e5a109702d32a2db062418688bec4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_aspnet-launchsettings-exposure-asp-net-launch-settings-exposure.yaml`](../../pocs/2026/2026_aspnet-launchsettings-exposure-asp-net-launch-settings-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/aspnet-launchsettings-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/aspnet-launch-settings-exposure_28633
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/a4073d5e5c1f641aba2bd96b1eddb70c5a534196
- https://s4e.io/tools/aspnet-launch-settings-exposure-detection-scanner
