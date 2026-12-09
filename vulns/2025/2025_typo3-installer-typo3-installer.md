---
title: 'typo3-installer: TYPO3 Installer'
cve: ''
severity: 中危
type: ''
vendor: typo3
product: typo3installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/typo3-installer.yaml
biupoc_url: https://poc.biu.life/ti/Bz3pNW3i1W5MpiNyZ_-DmWI_EiUN8o-IUrfpdI8p29W00CjDwXlfuGN5MWUUTZalXOs
references:
- https://packagist.org/packages/typo3/cms-install
- https://docs.typo3.org/permalink/t3coreapi:installation-index
- https://get.typo3.org/
- https://docs.typo3.org/m/typo3/tutorial-getting-started/main/en-us/Installation/Index.html
- https://github.com/simonschaufi/typo3-installer
- https://docs.typo3.org/m/typo3/guide-installation/9.5/en-us/QuickInstall/GetAndUnpack/Index.html
- https://get.typo3.org/version
- https://typo3.com/
- https://docs.typo3.org/m/typo3/tutorial-getting-started/main/en-us/Installation/Setup.html
- https://github.com/netcoop/typo3-installer
---

# typo3-installer: TYPO3 Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bz3pNW3i1W5MpiNyZ_-DmWI_EiUN8o-IUrfpdI8p29W00CjDwXlfuGN5MWUUTZalXOs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：typo3installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

TYPO3 is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: typo3-installer

info:
  name: TYPO3 Installer
  author: DhiyaneshDk
  severity: medium
  description: TYPO3 is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:typo3:typo3:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: typo3
    product: typo3
    shodan-query: title:"Installing TYPO3 CMS"
  tags: misconfig,typo3,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/typo3/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Installing TYPO3 CMS</title>"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a29e5e36963bfe468d22cbcf60d0a06e24c642cfdff7ba5c34ea8fbed0aa2165022058bbebf2e6cf83bea26bc0626cec2cec0a6d067a90c7ab599179223b17050bc7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_typo3-installer-typo3-installer.yaml`](../../pocs/2025/2025_typo3-installer-typo3-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/typo3-installer.yaml
- https://packagist.org/packages/typo3/cms-install
- https://docs.typo3.org/permalink/t3coreapi:installation-index
- https://get.typo3.org/
- https://docs.typo3.org/m/typo3/tutorial-getting-started/main/en-us/Installation/Index.html
- https://github.com/simonschaufi/typo3-installer
- https://docs.typo3.org/m/typo3/guide-installation/9.5/en-us/QuickInstall/GetAndUnpack/Index.html
- https://get.typo3.org/version
- https://typo3.com/
- https://docs.typo3.org/m/typo3/tutorial-getting-started/main/en-us/Installation/Setup.html
- https://github.com/netcoop/typo3-installer
