---
title: 'uvdesk-install: UVDesk Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: webkul
product: uvdesk install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uvdesk-install.yaml
biupoc_url: https://poc.biu.life/ti/6rR-ROOS5YteWPNH5vh0U1XhkWDcm4yQnoBDxLIABO12FkdpyuSAqFbSTgC-yIrRrQ33GkFBw_JiTg15
references:
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-on-ubuntu-uvdesk/
- https://docs.uvdesk.com/uvdemo/installation/installation-ubuntu.html
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-guide-uvdesk/
- https://www.uvdesk.com/en/blog/installation-open-source-helpdesk-uvdesk/
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-on-windows-uvdesk/
- https://docs.uvdesk.com/uvdemo/installation/installation-windows.html
- https://www.uvdesk.com/en/download/
- https://forums.uvdesk.com/topic/2226/installation-wizard-not-loading
- https://github.com/uvdesk/community-skeleton/discussions/896
- https://i12bretro.github.io/tutorials/0708.html
---

# uvdesk-install: UVDesk Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6rR-ROOS5YteWPNH5vh0U1XhkWDcm4yQnoBDxLIABO12FkdpyuSAqFbSTgC-yIrRrQ33GkFBw_JiTg15) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：uvdesk install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

UVDesk is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: uvdesk-install

info:
  name: UVDesk Installation Wizard
  author: DhiyaneshDk
  severity: high
  description: UVDesk is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:webkul:uvdesk:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: webkul
    product: uvdesk
    shodan-query: title:"UVDesk Helpdesk Community Edition - Installation Wizard"
  tags: misconfig,uvdesk,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "UVDesk Helpdesk Community Edition"
          - "Installation Wizard"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100df5b27c3536fdedefcfdf06ecb6832568e11f75ea0823e1645ad8dbced3c9597022079e31d6e8087f204c32dc2a13e619c141e837d3c4af0703b06661ae3c8497247:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uvdesk-install-uvdesk-installation-wizard.yaml`](../../pocs/2025/2025_uvdesk-install-uvdesk-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/uvdesk-install.yaml
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-on-ubuntu-uvdesk/
- https://docs.uvdesk.com/uvdemo/installation/installation-ubuntu.html
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-guide-uvdesk/
- https://www.uvdesk.com/en/blog/installation-open-source-helpdesk-uvdesk/
- https://www.uvdesk.com/en/blog/open-source-helpdesk-installation-on-windows-uvdesk/
- https://docs.uvdesk.com/uvdemo/installation/installation-windows.html
- https://www.uvdesk.com/en/download/
- https://forums.uvdesk.com/topic/2226/installation-wizard-not-loading
- https://github.com/uvdesk/community-skeleton/discussions/896
- https://i12bretro.github.io/tutorials/0708.html
