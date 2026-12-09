---
title: 'indegy-sensor-installer: Indegy Sensor Setup - Installer'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Indegy Sensor Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/indegy-sensor-installer.yaml
biupoc_url: https://poc.biu.life/ti/kVHZ0BueRgGSIg8NXflNFEXJvj62oh5SA5DGtMjJfG_2BsgDqLM3JULaoZFWLKKM9J7WyeOQbmDIZfynjpycbUyB
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/indegy-sensor-installer.yaml
- https://s4e.io/tools/indegy-sensor-installation-page-exposure-scanner
- https://docs.tenable.com/OT-security/Content/Installation/InstallTenableOTSensor.htm
- https://docs.tenable.com/tenable-core/OT-security-sensor/Content/PDF/Tenable_Core_OT_Security_Sensor-User_Guide.pdf
- https://www.tenable.com/press-releases/tenable-acquires-operational-technology-security-leader-indegy
- https://docs.tenable.com/OT-security/Content/Installation/SetuptheSensor.htm
- https://docs.tenable.com/OT-security/3_19/Content/PDF/Tenable_OT_Security-User_Guide.pdf
- https://www.tenable.com/downloads/ot-security
---

# indegy-sensor-installer: Indegy Sensor Setup - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kVHZ0BueRgGSIg8NXflNFEXJvj62oh5SA5DGtMjJfG_2BsgDqLM3JULaoZFWLKKM9J7WyeOQbmDIZfynjpycbUyB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Indegy Sensor Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Indegy Sensor is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: indegy-sensor-installer

info:
  name: Indegy Sensor Setup - Installer
  author: ritikchaddha
  severity: high
  description: Indegy Sensor is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Setup Wizard" http.favicon.hash:-1851491385
  tags: misconfig,indegy,sensor,installer,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/settings'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Setup Wizard</title>'

      - type: status
        status:
          - 200
# digest: 490a00463044022006aa6621aa1fa1237ed462b8f154a5422fff197e3e5b75b40a283ca7638075100220078b9285757c2918dd988523ae36c3dabf695010b914aa1216431c81808aa0df:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_indegy-sensor-installer-indegy-sensor-setup-installer.yaml`](../../pocs/2025/2025_indegy-sensor-installer-indegy-sensor-setup-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/indegy-sensor-installer.yaml
- https://s4e.io/tools/indegy-sensor-installation-page-exposure-scanner
- https://docs.tenable.com/OT-security/Content/Installation/InstallTenableOTSensor.htm
- https://docs.tenable.com/tenable-core/OT-security-sensor/Content/PDF/Tenable_Core_OT_Security_Sensor-User_Guide.pdf
- https://www.tenable.com/press-releases/tenable-acquires-operational-technology-security-leader-indegy
- https://docs.tenable.com/OT-security/Content/Installation/SetuptheSensor.htm
- https://docs.tenable.com/OT-security/3_19/Content/PDF/Tenable_OT_Security-User_Guide.pdf
- https://www.tenable.com/downloads/ot-security
