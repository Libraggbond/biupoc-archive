---
title: 'acemanager-login: ACEmanager Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ace manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/acemanager-login.yaml
biupoc_url: https://poc.biu.life/ti/x1H7GILGD_LioCiGidkMhquAa3QowGiWizUK6kieW-cLGHm7e3JYgfqhSLu7J_SaBZqB5c0gfGp2
references:
- https://github.com/ShadowHackrs/Nuclei-templates/blob/main/acemanager-login.yaml
- https://forum.sierrawireless.com/t/acemanager-login-issues/16613
- https://www.nexsens.com/knowledge-base/change-settings-rv50-modem-using-acemanager.htm
- https://fieldeffect.com/blog/seven-year-old-vulnerability-in-sierra-wireless-routers-exploited
- https://www.cisa.gov/news-events/ics-advisories/icsa-23-026-04
- https://forum.sierrawireless.com/t/cannot-connect-to-acemanager-on-ls300/22846
- http://www.talosintelligence.com/vulnerability_reports/TALOS-2018-0756
- https://customercommunity.sierrawireless.com/s/article/How-to-log-in-to-an-ACEmanager-on-ALEOS-router
---

# acemanager-login: ACEmanager Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x1H7GILGD_LioCiGidkMhquAa3QowGiWizUK6kieW-cLGHm7e3JYgfqhSLu7J_SaBZqB5c0gfGp2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ace manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ACEManager was detected. ACEManager is a configuration and diagnostic tool for the Sierra Wireless AirLink Raven modems.fofa: app="ACEmanager"

## PoC

```yaml
id: acemanager-login

info:
  name: ACEmanager Detection
  author: pussycat0x
  severity: info
  verified: true
  description: |-
    ACEManager was detected. ACEManager is a configuration and diagnostic tool for the Sierra Wireless AirLink Raven modems.
    fofa: app="ACEmanager"
  tags: panel,login,tech,acemanager
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /
    expression: |
      response.status == 200 && 
      response.body.ibcontains(b'<title>::: ACEmanager :::</title>')
expression: r0()
```

独立文件：[`pocs/2025/2025_acemanager-login-acemanager-detection.yaml`](../../pocs/2025/2025_acemanager-login-acemanager-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/acemanager-login.yaml
- https://github.com/ShadowHackrs/Nuclei-templates/blob/main/acemanager-login.yaml
- https://forum.sierrawireless.com/t/acemanager-login-issues/16613
- https://www.nexsens.com/knowledge-base/change-settings-rv50-modem-using-acemanager.htm
- https://fieldeffect.com/blog/seven-year-old-vulnerability-in-sierra-wireless-routers-exploited
- https://www.cisa.gov/news-events/ics-advisories/icsa-23-026-04
- https://forum.sierrawireless.com/t/cannot-connect-to-acemanager-on-ls300/22846
- http://www.talosintelligence.com/vulnerability_reports/TALOS-2018-0756
- https://customercommunity.sierrawireless.com/s/article/How-to-log-in-to-an-ACEmanager-on-ALEOS-router
