---
title: 'rancher-incomplete-setup: Rancher - Incomplete Setup Exposure'
cve: ''
severity: 低危
type: ''
vendor: suse
product: Rancher
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/rancher-incomplete-setup.yaml
biupoc_url: https://poc.biu.life/ti/KEesX_clPQAZ7fWpZkzHC30O48JnPCqE4law_aTm7grbzLwkZhWq-MEwpCnFFnCRTtITrkkP-zf9prXfzzsW5wSvR3X5M5E
references:
- https://pentest-tools.com/vulnerabilities-exploits/rancher-incomplete-setup-exposure_28674
- https://s4e.io/tools/rancher-incomplete-setup-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/45457269eae5c18d7bdd869d88c94754cb3df019
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/rancher-incomplete-setup.yaml
---

# rancher-incomplete-setup: Rancher - Incomplete Setup Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KEesX_clPQAZ7fWpZkzHC30O48JnPCqE4law_aTm7grbzLwkZhWq-MEwpCnFFnCRTtITrkkP-zf9prXfzzsW5wSvR3X5M5E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Rancher
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected Rancher installation was found with an incomplete first-time setup. The bootstrap login page was publicly accessible at /dashboard/auth/login, indicating an unconfigured instance that could have been targeted for unauthorized setup completion.

## PoC

```yaml
id: rancher-incomplete-setup

info:
  name: Rancher - Incomplete Setup Exposure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Rancher installation was found with an incomplete first-time setup. The bootstrap login page was publicly accessible at /dashboard/auth/login, indicating an unconfigured instance that could have been targeted for unauthorized setup completion.
  reference:
    - https://rancher.com/docs/rancher/v2.6/en/installation/
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Rancher"
    fofa-query: title="Rancher"
  tags: rancher,misconfig,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v3/settings/first-login"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"value":"true"'
          - '"name":"first-login"'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022077c348f3cfd9c822cbae862cccb1dc635c9899e0af60d8500a435c8f35f31315022100e4fb6109a18815e3b1e9744d7aa0258a6a25794647637e31300464b5910d76e7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rancher-incomplete-setup-rancher-incomplete-setup-exposure.yaml`](../../pocs/2026/2026_rancher-incomplete-setup-rancher-incomplete-setup-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/rancher-incomplete-setup.yaml
- https://pentest-tools.com/vulnerabilities-exploits/rancher-incomplete-setup-exposure_28674
- https://s4e.io/tools/rancher-incomplete-setup-exposure-detection-scanner
- https://cve.imfht.com/poc_detail/45457269eae5c18d7bdd869d88c94754cb3df019
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/rancher-incomplete-setup.yaml
