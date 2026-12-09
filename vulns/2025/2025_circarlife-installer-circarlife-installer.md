---
title: 'circarlife-installer: CirCarLife - Installer'
cve: ''
severity: 高危
type: ''
vendor: circontrol
product: CirCarLife
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/circarlife-setup.yaml
biupoc_url: https://poc.biu.life/ti/mAUlfV30JDxyFdfda1_qKyeW814HeZcVccITQr2T-XwziQxLcPVKnPoXh24P5ofotOtRfQ6zty6c6V_b
references:
- https://circontrol.com/
- https://circontrol.com/circarlife-new-short-form-catalogue/
- https://www.chargestar.com.au/wp-content/uploads/2021/08/EN_INSTALLATION-USER_MANUAL_Load-Management-Premium.pdf
- https://circontrol.com/installationmanual/manual-genionone-eng-1.pdf
- https://www.exploit-db.com/exploits/45384
- https://nvd.nist.gov/vuln/detail/CVE-2018-16672
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-7a5BEONi
- https://www.speakev.com/threads/circarlife-system-help.169946/
- https://circontrol.com/wp-content/uploads/2025/03/EN_M457B10-03-24A.pdf
- https://device.report/manual/16968741
---

# circarlife-installer: CirCarLife - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mAUlfV30JDxyFdfda1_qKyeW814HeZcVccITQr2T-XwziQxLcPVKnPoXh24P5ofotOtRfQ6zty6c6V_b) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CirCarLife
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A CirCarLife admin panel was accessed. CirCarLife is an internet-connected electric vehicle charging stationshodan: title:"- setup" html:"Modem setup"

## PoC

```yaml
id: circarlife-installer

info:
  name: CirCarLife - Installer
  author: geeknik
  severity: critical
  description: A CirCarLife admin panel was accessed. CirCarLife is an internet-connected electric vehicle charging station
  reference:
    - https://circontrol.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
    cpe: cpe:2.3:h:circontrol:circarlife:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"- setup" html:"Modem setup"
    product: circarlife
    vendor: circontrol
  tags: scada,circontrol,circarlife,setup,exposure,panel,installer,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/html/setup.html"

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "CirCarLife Scada"

      - type: word
        words:
          - "<title>- setup</title>"
          - "Network setup"
          - "Modem setup"
          - "Security setup"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ffc9850e9819a8e00100e37efca8f74b55188091bf53b728f2d96febdcac431d0220584392b95cc16714ba3176e330dc116496284611cfeaa50c9e198fa0ead6c7ea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_circarlife-installer-circarlife-installer.yaml`](../../pocs/2025/2025_circarlife-installer-circarlife-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/circarlife-setup.yaml
- https://circontrol.com/
- https://circontrol.com/circarlife-new-short-form-catalogue/
- https://www.chargestar.com.au/wp-content/uploads/2021/08/EN_INSTALLATION-USER_MANUAL_Load-Management-Premium.pdf
- https://circontrol.com/installationmanual/manual-genionone-eng-1.pdf
- https://www.exploit-db.com/exploits/45384
- https://nvd.nist.gov/vuln/detail/CVE-2018-16672
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-7a5BEONi
- https://www.speakev.com/threads/circarlife-system-help.169946/
- https://circontrol.com/wp-content/uploads/2025/03/EN_M457B10-03-24A.pdf
- https://device.report/manual/16968741
