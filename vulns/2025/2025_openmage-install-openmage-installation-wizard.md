---
title: 'openmage-install: OpenMage Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: openmage
product: Open Mage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openmage-install.yaml
biupoc_url: https://poc.biu.life/ti/XyOPfLkrNCLCY05vjCaB2e4Vc6QM8siBLE-X1FtqzbO0sR8ePNfWzT2wTBoXsoYDCJbH_W178_EEraTomZn_
references:
- https://www.openmage.org/openmage/install.html
- https://docs.openmage.org/users/install/use-composer/
- https://github.com/OpenMage/magento-lts
- https://github.com/OpenMage/magento-lts/discussions/4088
- https://www.openmage.org/
- https://github.com/OpenMage/magento-lts/blob/main/install.php
- https://alanastorm.com/installing-openmage-bridging-a-generational-gap/
- https://magento.stackexchange.com/questions/316408/installing-migrating-openmage-magento-lts-to-existing-site-with-easy-upgrade
- https://github.com/OpenMage/magento-lts/blob/main/dev/openmage/install.sh
- https://www.openmage.org/magento-lts/migration-guide.html
---

# openmage-install: OpenMage Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XyOPfLkrNCLCY05vjCaB2e4Vc6QM8siBLE-X1FtqzbO0sR8ePNfWzT2wTBoXsoYDCJbH_W178_EEraTomZn_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Open Mage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenMage is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: openmage-install

info:
  name: OpenMage Installation Wizard
  author: DhiyaneshDk
  severity: high
  description: OpenMage is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:openmage:openmage:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: openmage
    product: openmage
    shodan-query: title:"OpenMage Installation Wizard"
  tags: misconfig,openmage,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.php/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "OpenMage Installation Wizard"

      - type: status
        status:
          - 200
# digest: 490a004630440220399a2cb6d61bad4266ca5dd37f86c05b6721f0f2d86908979f2705489e1a4d76022075643de8306b5c18f125439253885c477c05fa2203271b8c5f31397c4c0922a3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_openmage-install-openmage-installation-wizard.yaml`](../../pocs/2025/2025_openmage-install-openmage-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openmage-install.yaml
- https://www.openmage.org/openmage/install.html
- https://docs.openmage.org/users/install/use-composer/
- https://github.com/OpenMage/magento-lts
- https://github.com/OpenMage/magento-lts/discussions/4088
- https://www.openmage.org/
- https://github.com/OpenMage/magento-lts/blob/main/install.php
- https://alanastorm.com/installing-openmage-bridging-a-generational-gap/
- https://magento.stackexchange.com/questions/316408/installing-migrating-openmage-magento-lts-to-existing-site-with-easy-upgrade
- https://github.com/OpenMage/magento-lts/blob/main/dev/openmage/install.sh
- https://www.openmage.org/magento-lts/migration-guide.html
