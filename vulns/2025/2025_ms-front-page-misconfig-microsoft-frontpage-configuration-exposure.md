---
title: 'ms-front-page-misconfig: Microsoft FrontPage Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: microsoft
product: Microsoft FrontPage Configuration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/ms-front-page-misconfig.yaml
biupoc_url: https://poc.biu.life/ti/2aWQjO2om-TELZXwoSwkLeWmAvnO4zRkZ08bVPLpBPmc1Yw1eMmi-dC-ZThwoVW0DEAHJWlIgoGUaEPE764DSVnNKxbOP8-OUZ5IdEo5R6k7sNApP2U
references:
- https://www.acunetix.com/vulnerabilities/web/microsoft-frontpage-configuration-information/
- https://s4e.io/tools/microsoft-frontpage-configuration-exposure-scanner
- https://www.tenable.com/plugins/was/112772
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://beaglesecurity.com/blog/vulnerability/insecure-frontpage-extensions-configuration-found.html
- https://chawdamrunal.medium.com/i-found-microsoft-server-extensions-vti-pvt-ed53a50488cd
- https://hackerone.com/reports/2180018
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-078
- https://insecure.org/sploits/frontpage.extensions.configuration_files.html
---

# ms-front-page-misconfig: Microsoft FrontPage Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2aWQjO2om-TELZXwoSwkLeWmAvnO4zRkZ08bVPLpBPmc1Yw1eMmi-dC-ZThwoVW0DEAHJWlIgoGUaEPE764DSVnNKxbOP8-OUZ5IdEo5R6k7sNApP2U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Microsoft FrontPage Configuration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microsoft FrontPage Server Extensions configuration files were accessible, exposing version details, directory paths, and other configurations. This was a common misconfiguration on old (2000s) IIS servers with FrontPage Server Extensions installed.

## PoC

```yaml
id: ms-front-page-misconfig

info:
  name: Microsoft FrontPage Configuration - Exposure
  author: JTeles,pikpikcu
  severity: low
  description: |
    Microsoft FrontPage Server Extensions configuration files were accessible, exposing version details, directory paths, and other configurations. This was a common misconfiguration on old (2000s) IIS servers with FrontPage Server Extensions installed.
  reference:
    - https://docs.microsoft.com/en-us/archive/blogs/fabdulwahab/security-protecting-sharepoint-server-applications
    - https://www.tenable.com/plugins/was/112772
    - https://stackoverflow.com/questions/1163820/what-are-vti-cnf-vti-pvt-vti-script-and-vti-txt-folders
  metadata:
    verified: true
    max-request: 2
  tags: misconfig,exposure,frontpage,microsoft,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_vti_inf.html"
      - "{{BaseURL}}/_vti_pvt/service.cnf"
      - "{{BaseURL}}/_vti_pvt/access.cnf"
      - "{{BaseURL}}/_vti_txt/default.wti/All.cat"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "vti_extenderversion:"
          - "FPVersion="
          - "PasswordDir:"
          - "Catalog for database:"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502210085c1f055402b7700664d75f0d9327fceb3adcdafb3792a02931b2d2ab13330150220024fa562eadf85e666d9f219cca316f56eea727d409500f33c136bcdfc49b7f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ms-front-page-misconfig-microsoft-frontpage-configuration-exposure.yaml`](../../pocs/2025/2025_ms-front-page-misconfig-microsoft-frontpage-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/ms-front-page-misconfig.yaml
- https://www.acunetix.com/vulnerabilities/web/microsoft-frontpage-configuration-information/
- https://s4e.io/tools/microsoft-frontpage-configuration-exposure-scanner
- https://www.tenable.com/plugins/was/112772
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://beaglesecurity.com/blog/vulnerability/insecure-frontpage-extensions-configuration-found.html
- https://chawdamrunal.medium.com/i-found-microsoft-server-extensions-vti-pvt-ed53a50488cd
- https://hackerone.com/reports/2180018
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-078
- https://insecure.org/sploits/frontpage.extensions.configuration_files.html
