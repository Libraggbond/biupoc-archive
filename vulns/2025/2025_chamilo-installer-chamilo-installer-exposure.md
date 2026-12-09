---
title: 'chamilo-installer: Chamilo Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: chamilo
product: chamilo-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/chamilo-installer.yaml
biupoc_url: https://poc.biu.life/ti/27gTp5Um8D4Pkfs-Njc03keFA0c91wZoRS03lEkqW9uIKmd7i_at3XNQk4nUxkCjPmmOfynoX_GxbA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/chamilo-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://feedly.com/cve/CVE-2022-0087
- https://github.com/projectdiscovery/nuclei-templates
- https://nvd.nist.gov/vuln/detail/CVE-2026-33715
---

# chamilo-installer: Chamilo Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/27gTp5Um8D4Pkfs-Njc03keFA0c91wZoRS03lEkqW9uIKmd7i_at3XNQk4nUxkCjPmmOfynoX_GxbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：chamilo-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Chamilo is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: chamilo-installer

info:
  name: Chamilo Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Chamilo is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:chamilo:chamilo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: chamilo
    product: chamilo
    shodan-query: title:"Chamilo has not been installed"
  tags: misconfig,chamilo,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/main/install/index.php'

    stop-at-first-match: true

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - 'Chamilo installation'
          - 'Installation Language'
        condition: and

      - type: word
        part: body
        words:
          - '<title>Chamilo has not been installed</title>'
# digest: 4a0a00473045022100c969537ba9f44ee924d6a11012b2d7376f500adff93fc7c18e09584e03e03f7802204f1cbd5d5262983713ccae2f641d44daff8294d7d4c8230bbceb5106bc466a96:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_chamilo-installer-chamilo-installer-exposure.yaml`](../../pocs/2025/2025_chamilo-installer-chamilo-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/chamilo-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://feedly.com/cve/CVE-2022-0087
- https://github.com/projectdiscovery/nuclei-templates
- https://nvd.nist.gov/vuln/detail/CVE-2026-33715
