---
title: 'imprivata-installer: Imprivata Appliance Installation Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Imprivata Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/imprivata-installer.yaml
biupoc_url: https://poc.biu.life/ti/aGPjzIgxSiXwY3nWfFAq80Hcg2fu1IwbWUkAGZc77aJecZyyeipfqhtiecKPmBEjkAGStWJ1CUXOtYsp4KQ6iDDFHthB18fYghd6
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/imprivata-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.imprivata.com/onesign/content/topics/imprivataplatform/appliance/virtualappliances/vmwaredeploy.html
- https://docs.imprivata.com/onesign/content/pdfs/virtualapplianceguide.pdf
---

# imprivata-installer: Imprivata Appliance Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aGPjzIgxSiXwY3nWfFAq80Hcg2fu1IwbWUkAGZc77aJecZyyeipfqhtiecKPmBEjkAGStWJ1CUXOtYsp4KQ6iDDFHthB18fYghd6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Imprivata Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Imprivata Appliance is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: imprivata-installer

info:
  name: Imprivata Appliance Installation Exposure
  author: ritikchaddha
  severity: medium
  description: Imprivata Appliance is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Appliance Setup Wizard"
  tags: misconfig,imprivata,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wizard/base.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Appliance Setup Wizard'
          - 'Imprivata'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e2dea0f279e7892af50b79d97ee6984563051719461de22d01aaecd0fb4bf2e5022100a51d2924a35063fd06919816444669ab9808ba9f242c897d52aba7b5baa8fd5b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_imprivata-installer-imprivata-appliance-installation-exposure.yaml`](../../pocs/2025/2025_imprivata-installer-imprivata-appliance-installation-exposure.yaml)


## 参考链接

- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/imprivata-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.imprivata.com/onesign/content/topics/imprivataplatform/appliance/virtualappliances/vmwaredeploy.html
- https://docs.imprivata.com/onesign/content/pdfs/virtualapplianceguide.pdf
