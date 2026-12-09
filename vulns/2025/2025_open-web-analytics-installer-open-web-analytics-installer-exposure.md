---
title: 'open-web-analytics-installer: Open Web Analytics Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Open Web Analytics Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/open-web-analytics-installer.yaml
biupoc_url: https://poc.biu.life/ti/UpI2w9QZv0i1-hrkNStJTK4yG2WpAhOS32_e1Fz5zd2EGaAh1WEGvDJjrNUd_2f13uvpS65zzpbHxcrd5YuAkxLqIfBsoI_6GyOn0vYseA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/open-web-analytics-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://github.com/Open-Web-Analytics/Open-Web-Analytics/wiki/Installation
- https://security.snyk.io/vuln/SNYK-PHP-OPENWEBANALYTICSOPENWEBANALYTICS-2430346
- https://www.openwebanalytics.com/
- https://github.com/Open-Web-Analytics/Open-Web-Analytics
- https://github.com/dhiyaneshdk
---

# open-web-analytics-installer: Open Web Analytics Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UpI2w9QZv0i1-hrkNStJTK4yG2WpAhOS32_e1Fz5zd2EGaAh1WEGvDJjrNUd_2f13uvpS65zzpbHxcrd5YuAkxLqIfBsoI_6GyOn0vYseA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Open Web Analytics Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Open Web Analytics is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: open-web-analytics-installer

info:
  name: Open Web Analytics Installer - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Open Web Analytics is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"OWA CONFIG SETTINGS"
  tags: misconfig,open-web-analytics,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installation - Open Web Analytics'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022061213f8ffe0a9c34c546e7ceb28fa9f3e61d9332aa99924a8af504baa9ad5b95022100aba5b7b0e70262b478ebf1fc727e2fb91cc3b23cac0d7a4d5237683f3a0d9143:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_open-web-analytics-installer-open-web-analytics-installer-exposure.yaml`](../../pocs/2025/2025_open-web-analytics-installer-open-web-analytics-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/open-web-analytics-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/open-web-analytics-panel.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://github.com/Open-Web-Analytics/Open-Web-Analytics/wiki/Installation
- https://security.snyk.io/vuln/SNYK-PHP-OPENWEBANALYTICSOPENWEBANALYTICS-2430346
- https://www.openwebanalytics.com/
- https://github.com/Open-Web-Analytics/Open-Web-Analytics
- https://github.com/dhiyaneshdk
