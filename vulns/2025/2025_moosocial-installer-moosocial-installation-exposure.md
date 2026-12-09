---
title: 'moosocial-installer: mooSocial Installation - Exposure'
cve: ''
severity: 高危
type: ''
vendor: moosocial
product: moosocial installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/moosocial-installer.yaml
biupoc_url: https://poc.biu.life/ti/IcH3e3W7Y80MXdNkRAcP_fPHCGJ-XW11oDxyRHdsaoqJ8exlUrSAOBfY6lA-78kc23s8sEFTeX9E9udy_d6HEtLYWHWZ4w
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/moosocial-web-installer-scanner
- https://mygit.osfipin.com/release/157148884
- https://moosocial.com/knowledge-base/install-moosocial/
- https://moosocial.com/knowledge-base/downloading-installing-moosocial/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/
- https://community.moosocial.com/videos/view/97/how-to-install-moosocial-script
---

# moosocial-installer: mooSocial Installation - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IcH3e3W7Y80MXdNkRAcP_fPHCGJ-XW11oDxyRHdsaoqJ8exlUrSAOBfY6lA-78kc23s8sEFTeX9E9udy_d6HEtLYWHWZ4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：moosocial installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: moosocial-installer

info:
  name: mooSocial Installation - Exposure
  author: ritikchaddha
  severity: high
  classification:
    cpe: cpe:2.3:a:moosocial:moosocial:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: moosocial
    product: moosocial
    shodan-query: html:"mooSocial Installation"
  tags: exposure,moosocial,misconfig,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Welcome to mooSocial Installation'

      - type: status
        status:
          - 200
# digest: 490a0046304402205ceaa8eb8ba31f132dbe4f0fc30eadd036e76fc360ed2f2673ac58ce84275aaa022016b76db694ade2c2ffefb486b9dfc0ae813dd50e2c0218b44ddc4473e379c9e4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_moosocial-installer-moosocial-installation-exposure.yaml`](../../pocs/2025/2025_moosocial-installer-moosocial-installation-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/moosocial-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/moosocial-web-installer-scanner
- https://mygit.osfipin.com/release/157148884
- https://moosocial.com/knowledge-base/install-moosocial/
- https://moosocial.com/knowledge-base/downloading-installing-moosocial/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/
- https://community.moosocial.com/videos/view/97/how-to-install-moosocial-script
