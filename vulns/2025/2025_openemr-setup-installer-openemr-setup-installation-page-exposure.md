---
title: 'openemr-setup-installer: OpenEMR Setup Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: open-emr
product: OpenEMR Setup Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openemr-setup-installer.yaml
biupoc_url: https://poc.biu.life/ti/-BfdqPzwTbP9sQEGcnqQLz5A8PjWQzn-5PdrSsv8amQokq2zeXzfDMVEtb2TGLHymG-usrpCzCQR9BfkzfYiTzBPUWHGcyidrysSDMjXU2w8c_4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/openemr-setup-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
---

# openemr-setup-installer: OpenEMR Setup Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-BfdqPzwTbP9sQEGcnqQLz5A8PjWQzn-5PdrSsv8amQokq2zeXzfDMVEtb2TGLHymG-usrpCzCQR9BfkzfYiTzBPUWHGcyidrysSDMjXU2w8c_4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：OpenEMR Setup Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed OpenEMR setup installation pages which could allow unauthorized access or information disclosure.

## PoC

```yaml
id: openemr-setup-installer

info:
  name: OpenEMR Setup Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed OpenEMR setup installation pages which could allow unauthorized access or information disclosure.
  reference:
    - https://www.open-emr.org/
  classification:
    cpe: cpe:2.3:a:open-emr:openemr:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: open-emr
    product: openemr
    shodan-query: title:"OpenEMR Setup Tool"
  tags: misconfig,install,exposure,openemr,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>OpenEMR Setup Tool</title>"

      - type: status
        status:
          - 200
# digest: 4a0a004730450221008024f6ef33b8c07b247a9a048acad4f400d2e2ed8e49fb156f7a54991c2aba4e0220242cd5eb1cd79a46d1111b47ff4509a615db477b8b375e8ee662ea584eb554d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_openemr-setup-installer-openemr-setup-installation-page-exposure.yaml`](../../pocs/2025/2025_openemr-setup-installer-openemr-setup-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openemr-setup-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/openemr-setup-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
