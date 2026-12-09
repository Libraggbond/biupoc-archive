---
title: 'phpwind-installer: phpwind Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: phpwind
product: phpwind_installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpwind-installer.yaml
biupoc_url: https://poc.biu.life/ti/LuQL2NsOvn1RR8jaEoBO3hxqlNRLcHzNlMWeQuHJBcVyZH6AffNDqIRF_6Bahh0VAv2QbBob-pRxdA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpwind-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
---

# phpwind-installer: phpwind Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LuQL2NsOvn1RR8jaEoBO3hxqlNRLcHzNlMWeQuHJBcVyZH6AffNDqIRF_6Bahh0VAv2QbBob-pRxdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpwind_installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

phpwind is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: phpwind-installer

info:
  name: phpwind Installer Exposure
  author: tess
  severity: high
  description: phpwind is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:phpwind:phpwind:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpwind
    product: phpwind
    shodan-query: title:"Powered by phpwind"
  tags: misconfig,phpwind,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php?a=check'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Powered by phpwind</title>'
          - '安装'
        condition: and

      - type: word
        part: body
        words:
          - "You have installed. To reinstall, you need to clear the data/install.lock file"
          - "您已经安装过，需要重新安装请先删除data/install.lock文件"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a0046304402204a4118a5e0fab0d5254569892acf010c1b8d9c89f713eeffbbb8979168b0cdb40220793086885f1448dcaca192a01b328fee6b36f0502609bd149e7a7d33871d2797:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpwind-installer-phpwind-installer-exposure.yaml`](../../pocs/2025/2025_phpwind-installer-phpwind-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpwind-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.3
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
