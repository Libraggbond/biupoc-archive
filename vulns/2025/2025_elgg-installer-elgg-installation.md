---
title: 'elgg-installer: Elgg - Installation'
cve: ''
severity: 高危
type: ''
vendor: elgg
product: elgg installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/elgg-install.yaml
biupoc_url: https://poc.biu.life/ti/Mg68F7shWEt3xcpltYpmCPxZ0P1JmCdT48OVgIrZMVRoa2MDQqHclvVTsxao615jloVRRUc
references:
- http://learn.elgg.org/en/stable/intro/install.html
- http://learn.elgg.org/en/stable/intro/install/ubuntu.html
- https://elgg.org/discussion/view/699727/installing-elgg
- https://installatron.com/elgg/install
- https://www.digitalocean.com/community/tutorials/how-to-install-and-setup-elgg-on-a-debian-or-ubuntu-vps--2
- https://www.tecmint.com/elgg-create-social-networking-platform-in-ubuntu/
- https://elgg.org/about/download
- http://learn.elgg.org/en/stable/intro/install/virtual.html
- https://www.coldtrick.com/installing-elgg-1-9/
- https://hexmos.com/freedevtools/installerpedia/library/elgg-elgg/
---

# elgg-installer: Elgg - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Mg68F7shWEt3xcpltYpmCPxZ0P1JmCdT48OVgIrZMVRoa2MDQqHclvVTsxao615jloVRRUc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：elgg installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Elgg Installation was discovered.

## PoC

```yaml
id: elgg-installer

info:
  name: Elgg - Installation
  author: s4e-io
  severity: high
  description: Elgg Installation was discovered.
  reference:
    - https://github.com/elgg/elgg
  classification:
    cpe: cpe:2.3:a:elgg:elgg:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: elgg
    product: elgg
    fofa-query: title="Welcome to Elgg"
  tags: install,elgg,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body,"Elgg Install : Welcome", "Installing Elgg", "Welcome to Elgg")'
          - 'status_code == 200'
        condition: and
# digest: 4a0a00473045022100833b919c0614f341f7a41a826782a2682de9b58d69e2a09886a903ee3e7477c602207cd5979f4117db2ece12559093553a36020fb34ce9b83ac0026516f771d94b8c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elgg-installer-elgg-installation.yaml`](../../pocs/2025/2025_elgg-installer-elgg-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/elgg-install.yaml
- http://learn.elgg.org/en/stable/intro/install.html
- http://learn.elgg.org/en/stable/intro/install/ubuntu.html
- https://elgg.org/discussion/view/699727/installing-elgg
- https://installatron.com/elgg/install
- https://www.digitalocean.com/community/tutorials/how-to-install-and-setup-elgg-on-a-debian-or-ubuntu-vps--2
- https://www.tecmint.com/elgg-create-social-networking-platform-in-ubuntu/
- https://elgg.org/about/download
- http://learn.elgg.org/en/stable/intro/install/virtual.html
- https://www.coldtrick.com/installing-elgg-1-9/
- https://hexmos.com/freedevtools/installerpedia/library/elgg-elgg/
