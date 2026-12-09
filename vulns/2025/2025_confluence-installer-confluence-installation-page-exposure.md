---
title: 'confluence-installer: Confluence Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: atlassian
product: Confluence Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/confluence-installer.yaml
biupoc_url: https://poc.biu.life/ti/fAkYXrp-k7t-XOeQdbeGyzjUNhM9-SfBo-NidnlzxSKVcWW95nwJUq-rSwuqhKV7VGt2zkoy7JmboXL0hRHIBrHdqdu6N7niYw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
---

# confluence-installer: Confluence Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fAkYXrp-k7t-XOeQdbeGyzjUNhM9-SfBo-NidnlzxSKVcWW95nwJUq-rSwuqhKV7VGt2zkoy7JmboXL0hRHIBrHdqdu6N7niYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Confluence Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Confluence is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: confluence-installer

info:
  name: Confluence Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Confluence is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Choose your deployment type - Confluence"
  tags: misconfig,exposure,install,confluence,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/setupcluster-start.action"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Choose your deployment type - Confluence"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100860a4707fa989ca91461fbad1ff3adb2ca967e71e5e639481b5c0cca08349bf6022100f81e8c100c1a1d5d11ce497db28d084ca3d4df417c5087ff0e5d6da3c757ea6c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_confluence-installer-confluence-installation-page-exposure.yaml`](../../pocs/2025/2025_confluence-installer-confluence-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/confluence-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
