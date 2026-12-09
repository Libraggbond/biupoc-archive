---
title: 'ictbroadcast-installer: ICTBroadcast Installation Wizard'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ictbroadcast-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ictbroadcast-installer.yaml
biupoc_url: https://poc.biu.life/ti/v5eHcrCq62mP-nw5v2kHLdgTniPFLE9uCVo_dNrcUR9toilg3Q5MWXxxpCFSRr5OeUymyHXqvGa4rgqPPXi3xJUKhLR_
references:
- https://pentest-tools.com/vulnerabilities-exploits/ictbroadcast-installation-wizard_27950
- https://s4e.io/tools/ictbroadcast-installation-wizard-detection-scanner
- https://www.ictbroadcast.com/how-prepare-system-ictbroadcast-installation/
- https://www.ictbroadcast.com/do-you-have-any-installer-for-windows/
- https://www.ictbroadcast.com/setup-ictbroadcast-to-broadcast-telephone-calls-or-sms-messages-to-gsm-networks-mobile-numbers/
- https://www.ictbroadcast.com/
- https://www.ict.vision/ict-broadcast
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://www.voip-info.org/ictbroadcast-version-4-released/
- https://www.asterisk.org/asteriskexchange/ict-broadcast/
---

# ictbroadcast-installer: ICTBroadcast Installation Wizard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v5eHcrCq62mP-nw5v2kHLdgTniPFLE9uCVo_dNrcUR9toilg3Q5MWXxxpCFSRr5OeUymyHXqvGa4rgqPPXi3xJUKhLR_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ictbroadcast-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ICTBroadcast is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ictbroadcast-installer

info:
  name: ICTBroadcast Installation Wizard
  author: DhiyaneshDK
  severity: high
  description: |
    ICTBroadcast is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"ICTBroadcast"
  tags: misconfig,exposure,install,ictbroadcast,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ICTBroadcast[ICTBroadcast :: Installation]"

      - type: word
        part: content_type
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402204909b48db3f5db826bcad8c1633d56bd3ff2c9c1086094f1801a23c80df29233022061da6b2e0f18eeba21f133661ac18fdf8dfc0c9fe78db157da2ff57cef972815:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ictbroadcast-installer-ictbroadcast-installation-wizard.yaml`](../../pocs/2025/2025_ictbroadcast-installer-ictbroadcast-installation-wizard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ictbroadcast-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/ictbroadcast-installation-wizard_27950
- https://s4e.io/tools/ictbroadcast-installation-wizard-detection-scanner
- https://www.ictbroadcast.com/how-prepare-system-ictbroadcast-installation/
- https://www.ictbroadcast.com/do-you-have-any-installer-for-windows/
- https://www.ictbroadcast.com/setup-ictbroadcast-to-broadcast-telephone-calls-or-sms-messages-to-gsm-networks-mobile-numbers/
- https://www.ictbroadcast.com/
- https://www.ict.vision/ict-broadcast
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://www.voip-info.org/ictbroadcast-version-4-released/
- https://www.asterisk.org/asteriskexchange/ict-broadcast/
