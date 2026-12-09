---
title: 'vtiger-installer: Vtiger CRM Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: vtiger
product: vtiginstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/vtiger-installer.yaml
biupoc_url: https://poc.biu.life/ti/WeQkFpOzcoJ2yJBOUiLEBGGSlMF8iTecktAFTpnjmaivVoc3WTDp2s0VtFAD8H9p1ZYPAYB01xJ7y3UcSQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vtigercrm-data-exposed.yaml
- https://www.exploit-db.com/exploits/32794
- https://nvd.nist.gov/vuln/detail/CVE-2014-2268
- https://www.exploit-db.com/exploits/9450
- https://github.com/EmreOvunc/Vtiger-CRM-Vulnerabilities
- https://www.vtiger.com/security-center/
- https://www.navixia.com/blog/entry/navixia-find-critical-vulnerabilities-in-vtiger-crm-cve-2014-2268-cve-2014-2269.html
---

# vtiger-installer: Vtiger CRM Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WeQkFpOzcoJ2yJBOUiLEBGGSlMF8iTecktAFTpnjmaivVoc3WTDp2s0VtFAD8H9p1ZYPAYB01xJ7y3UcSQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：vtiginstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Vtiger CRM is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: vtiger-installer

info:
  name: Vtiger CRM Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Vtiger CRM is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:vtiger:vtiger_crm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: vtiger
    product: vtiger_crm
    shodan-query: html:"Welcome to Vtiger CRM"
  tags: misconfig,vtiger,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index.php?module=Install&view=Index'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installation Wizard'
          - 'Welcome to Vtiger CRM'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100b05d8fddc7003743f2562ff18b17460c736291d73fef656481354bc076ed10670220343c6943a0886512378671d9c168e8bbe784806d9f38a587b4c3471c14cbf4e2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vtiger-installer-vtiger-crm-installer-exposure.yaml`](../../pocs/2025/2025_vtiger-installer-vtiger-crm-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/vtiger-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/vtigercrm-data-exposed.yaml
- https://www.exploit-db.com/exploits/32794
- https://nvd.nist.gov/vuln/detail/CVE-2014-2268
- https://www.exploit-db.com/exploits/9450
- https://github.com/EmreOvunc/Vtiger-CRM-Vulnerabilities
- https://www.vtiger.com/security-center/
- https://www.navixia.com/blog/entry/navixia-find-critical-vulnerabilities-in-vtiger-crm-cve-2014-2268-cve-2014-2269.html
