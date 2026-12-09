---
title: 'sms-installer: SMS Gateway Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SMS Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sms-installer.yaml
biupoc_url: https://poc.biu.life/ti/XOQEj5plPniSzFQFBtBh1GrY78g_ZnUiHNH8pzLMDz6migNyiDJSwc-jbn4TezgfjRpV6DYkOObD5I4
references:
- https://docs.sms-gate.app/installation/
- https://sms-gateway.app/tutorials
- https://play.google.com/store/apps/details?id=com.smsrelay.app
- https://docs.jasminsms.com/en/latest/installation/index.html
- https://sms-gate.app/
- https://httpsms.com/
- https://www.youtube.com/watch?v=RDcjaOz0oCM
- https://techdocs.broadcom.com/us/en/ca-enterprise-software/other/Mobile-Device-Management/20-2/installing/installation-and-configuration/install-and-configure-ca-mdm-server-messaging/install-sms-gateway.html
- https://github.com/capcom6/android-sms-gateway/releases
- https://www.youtube.com/watch?v=aa7Rw1AwM8g
---

# sms-installer: SMS Gateway Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XOQEj5plPniSzFQFBtBh1GrY78g_ZnUiHNH8pzLMDz6migNyiDJSwc-jbn4TezgfjRpV6DYkOObD5I4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SMS Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SMS Gateway is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: sms-installer

info:
  name: SMS Gateway Installation
  author: ritikchaddha
  severity: high
  description: SMS Gateway is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"SMS Gateway | Installation"
  tags: misconfig,sms,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SMS Gateway | Installation'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b0b434723c078055ddf4612c50bf53d0184adb8ffec19460a721af44e2f5a0530221009cd7261025dc1de7a3ae2d02e2fe8529aab3b048ec7c291e8b70732809b0ea02:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sms-installer-sms-gateway-installation.yaml`](../../pocs/2025/2025_sms-installer-sms-gateway-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sms-installer.yaml
- https://docs.sms-gate.app/installation/
- https://sms-gateway.app/tutorials
- https://play.google.com/store/apps/details?id=com.smsrelay.app
- https://docs.jasminsms.com/en/latest/installation/index.html
- https://sms-gate.app/
- https://httpsms.com/
- https://www.youtube.com/watch?v=RDcjaOz0oCM
- https://techdocs.broadcom.com/us/en/ca-enterprise-software/other/Mobile-Device-Management/20-2/installing/installation-and-configuration/install-and-configure-ca-mdm-server-messaging/install-sms-gateway.html
- https://github.com/capcom6/android-sms-gateway/releases
- https://www.youtube.com/watch?v=aa7Rw1AwM8g
