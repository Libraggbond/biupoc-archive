---
title: 'gibbon-installer: Gibbon Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: gibbonedu
product: Gibbon Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gibbon-installer.yaml
biupoc_url: https://poc.biu.life/ti/6MXEaMItf6JmM4yPTgBiOtMtmPStWIeDjyIabtjl7lctIGqwJwiXFGUO9CxLNPLLyY4CE0f_C3m8kU4
references:
- https://www.scribd.com/document/750003702/nykaa
- https://docs.gibbonedu.org/introduction/installing-gibbon
- https://installatron.com/gibbon/install
- https://docs.gibbonedu.org/introduction/installation-options/local-installation/install-windows
- https://www.exploit-db.com/exploits/51903
- https://github.com/Zer0F8th/CVE-2023-34598
- https://pentest-tools.com/vulnerabilities-exploits/gibbon-lms-v25001-file-upload-to-rce_27078
- https://herolab.usd.de/en/security-advisories/usd-2023-0025/
---

# gibbon-installer: Gibbon Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6MXEaMItf6JmM4yPTgBiOtMtmPStWIeDjyIabtjl7lctIGqwJwiXFGUO9CxLNPLLyY4CE0f_C3m8kU4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Gibbon Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Gibbon is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: gibbon-installer

info:
  name: Gibbon Installer - Exposure
  author: DhiyaneshDK
  severity: high
  description: Gibbon is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    fofa-query: icon_hash="-165631681"
    product: gibbon
    vendor: gibbonedu
    shodan-query: http.favicon.hash:"-165631681"
  tags: misconfig,gibbon,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installer/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Gibbon Installer</title>'

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f8c591ccd3018d99f4cdadc42db6c5c248f337348e76f25e80273a32edc03db4022100f0a75942cf69b0cd6f587ffc0970ebc30d5b5921d987a77bf11b0984c5d1d1f1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gibbon-installer-gibbon-installer-exposure.yaml`](../../pocs/2025/2025_gibbon-installer-gibbon-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gibbon-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.gibbonedu.org/introduction/installing-gibbon
- https://installatron.com/gibbon/install
- https://docs.gibbonedu.org/introduction/installation-options/local-installation/install-windows
- https://www.exploit-db.com/exploits/51903
- https://github.com/Zer0F8th/CVE-2023-34598
- https://pentest-tools.com/vulnerabilities-exploits/gibbon-lms-v25001-file-upload-to-rce_27078
- https://herolab.usd.de/en/security-advisories/usd-2023-0025/
