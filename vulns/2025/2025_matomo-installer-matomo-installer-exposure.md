---
title: 'matomo-installer: Matomo Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: matomo
product: Matomo Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/matomo-installer.yaml
biupoc_url: https://poc.biu.life/ti/NboLiszHWIgEMonW6Wvlce2e_vgWv8wzrMlF0PPjP6oK0u1RTPa5cn4MSEsPqdJI_AR36FQovJbQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/matomo-org/matomo-nginx/issues/69
- https://matomo.org/faq/how-to-install/manage-secure-access-to-the-matomo-installer/
- https://forum.matomo.org/t/how-to-harden-a-matomo-installation/49765
- https://matomo.org/faq/on-premise/installing-matomo/
- https://matomo.org/security/
---

# matomo-installer: Matomo Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NboLiszHWIgEMonW6Wvlce2e_vgWv8wzrMlF0PPjP6oK0u1RTPa5cn4MSEsPqdJI_AR36FQovJbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Matomo Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Matomo is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: matomo-installer

info:
  name: Matomo Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Matomo is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:matomo:matomo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: matomo
    product: matomo
    shodan-query: title:"Matomo"
  tags: misconfig,matomo,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Matomo"
          - "Installation status"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d0db0c16ba9046ce33530fef1615b874a45d42cef5c19e408ad11c2e1adf8fa2022100bf7516fdda0de5c789a28c5a4703cf92477f1ecaed16ee43216eb85b86ce8dcd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_matomo-installer-matomo-installer-exposure.yaml`](../../pocs/2025/2025_matomo-installer-matomo-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/matomo-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/matomo-org/matomo-nginx/issues/69
- https://matomo.org/faq/how-to-install/manage-secure-access-to-the-matomo-installer/
- https://forum.matomo.org/t/how-to-harden-a-matomo-installation/49765
- https://matomo.org/faq/on-premise/installing-matomo/
- https://matomo.org/security/
