---
title: 'concrete-installer: Concrete Installer'
cve: ''
severity: 高危
type: ''
vendor: concretecms
product: Concrete Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/concrete-installer.yaml
biupoc_url: https://poc.biu.life/ti/pqX7FN44TX4nQYHqy4KwfJSHiX0S5I_wbRIeMzJ8tK2IcCkzk9Nm1vhs8nPM2oBmFZ8
references:
- https://github.com/concretecms/concretecms
- https://github.com/Remo/concrete5-package-installer
- https://github.com/concretecms/sample_composer_package
- https://github.com/concretecms/migration_tool
- https://www.sanantonioconcretecontractors.com/
- https://www.lasvegasconcretepros.com/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.nrmca.org/certifications/pervious-concrete-contractor-certification-program-applications/
---

# concrete-installer: Concrete Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pqX7FN44TX4nQYHqy4KwfJSHiX0S5I_wbRIeMzJ8tK2IcCkzk9Nm1vhs8nPM2oBmFZ8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Concrete Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Concrete is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: concrete-installer

info:
  name: Concrete Installer
  author: pussycat0x
  severity: high
  description: Concrete is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:concretecms:concrete_cms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: concretecms
    product: concrete_cms
    shodan-query: title:"Install concrete"
  tags: misconfig,exposure,install,concrete,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "install concrete"
          - "choose language"
        condition: and
        case-insensitive: true

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402205aba3d64c29df639ad8baf0415f06d65fde395a2666af88842d723775d57e0ed022054c356e5f67ebc331cfc8301e55c1c3f3e515e9645c5c5f162daaf2eb2c35a0f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_concrete-installer-concrete-installer.yaml`](../../pocs/2025/2025_concrete-installer-concrete-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/concrete-installer.yaml
- https://github.com/concretecms/concretecms
- https://github.com/Remo/concrete5-package-installer
- https://github.com/concretecms/sample_composer_package
- https://github.com/concretecms/migration_tool
- https://www.sanantonioconcretecontractors.com/
- https://www.lasvegasconcretepros.com/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.nrmca.org/certifications/pervious-concrete-contractor-certification-program-applications/
