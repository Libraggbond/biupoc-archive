---
title: 'emby-installer: Emby Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: emby installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/emby-installer.yaml
biupoc_url: https://poc.biu.life/ti/OZyoS7VcH6JymIk5q_79-gK6aBd8YfPt4hVl7wfGdGJ55zqvMkpWCp1ZEwnMMWQCl7iCSWUs2TQ_aGyOMs4PcCUbEQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/emby-installation-page-exposure_27146
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.2
- https://cve.imfht.com/poc_detail/8d376a3c03214a60c6807245d4cb4cb11bbafaf8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/emby/emby-installer.yaml
---

# emby-installer: Emby Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OZyoS7VcH6JymIk5q_79-gK6aBd8YfPt4hVl7wfGdGJ55zqvMkpWCp1ZEwnMMWQCl7iCSWUs2TQ_aGyOMs4PcCUbEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：emby installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a Emby Installer Page.

## PoC

```yaml
id: emby-installer

info:
  name: Emby Installation Page - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a Emby Installer Page.
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Emby" && body="wizard" && icon_hash="1399717985"
  tags: install,emby,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/web/index.html?start=wizard#!/wizard/wizardstart.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Auto-Install"
          - "emby-elements"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008603ae0e93dd35c3680735e35761061f42359b5d276ae2b5716aaf1ddc76730f022056eef82dde8aa40402b04198f7eb984f4f74a487cf76a333a744fd151069ed68:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_emby-installer-emby-installation-page-exposure.yaml`](../../pocs/2025/2025_emby-installer-emby-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/emby-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/emby-installation-page-exposure_27146
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.2
- https://cve.imfht.com/poc_detail/8d376a3c03214a60c6807245d4cb4cb11bbafaf8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/emby/emby-installer.yaml
