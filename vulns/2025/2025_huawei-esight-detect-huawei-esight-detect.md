---
title: 'huawei-esight-detect: Huawei ESight Detect'
cve: ''
severity: 低危
type: ''
vendor: 华为
product: HuaweiESightDetect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/huawei-esight-detect.yaml
biupoc_url: https://poc.biu.life/ti/EkLTQ67UL40xFBCI6verROqWpvydsH3-ZEpWPEzpWhHITMaNCqbI4TlDzgqZVE9PlXq35tM8Fvg6
references:
- https://e.huawei.com/en/products/esight
- https://support.huawei.com/enterprise/en/doc/EDOC1100328557/6fcebae5/network-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/af738386/network-device-management
- https://e.huawei.com/en/documents/products/esight/9052b140a4d64bb9a5335e1943d1eca8
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/8b5cd7b1/introduction-to-storage-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100296962/a285cff6/viewing-the-esight-deployment-mode
- https://support.huawei.com/enterprise/en/doc/EDOC1100387632/7b293e51/cli-example-for-configuring-a-device-to-connect-to-esight-using-snmpv3
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/87f05922/link-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100268456/147a8fb7/wlan-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100346775/6fcebae5/network-management
---

# huawei-esight-detect: Huawei ESight Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EkLTQ67UL40xFBCI6verROqWpvydsH3-ZEpWPEzpWhHITMaNCqbI4TlDzgqZVE9PlXq35tM8Fvg6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：HuaweiESightDetect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Huawei ESight api接口存在漏洞，攻击者通过泄漏的信息可以获得账号密码登录后台。------------ SerialNumber 后8位即为初始密码------------fofa: app="ESight-ESight-ESight"

## PoC

```yaml
id: huawei-esight-detect

info:
  name: Huawei ESight Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    Huawei ESight api接口存在漏洞，攻击者通过泄漏的信息可以获得账号密码登录后台。
    ------------ SerialNumber 后8位即为初始密码------------
    fofa: app="ESight-ESight-ESight"
  references:
    - https://www.exploit-db.com/exploits/50047
  tags: huawei,esight,panel
  created: 2024/05/10

rules:
  r0:
    request:
      method: GET
      path: /sso/login.action
    expression: |
      response.status == 200 &&
      response.body.bcontains(b'src="/sso/themes/default/images/esight_frontground.png"')
expression: r0()
```

独立文件：[`pocs/2025/2025_huawei-esight-detect-huawei-esight-detect.yaml`](../../pocs/2025/2025_huawei-esight-detect-huawei-esight-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/huawei-esight-detect.yaml
- https://e.huawei.com/en/products/esight
- https://support.huawei.com/enterprise/en/doc/EDOC1100328557/6fcebae5/network-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/af738386/network-device-management
- https://e.huawei.com/en/documents/products/esight/9052b140a4d64bb9a5335e1943d1eca8
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/8b5cd7b1/introduction-to-storage-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100296962/a285cff6/viewing-the-esight-deployment-mode
- https://support.huawei.com/enterprise/en/doc/EDOC1100387632/7b293e51/cli-example-for-configuring-a-device-to-connect-to-esight-using-snmpv3
- https://support.huawei.com/enterprise/en/doc/EDOC1100296941/87f05922/link-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100268456/147a8fb7/wlan-management
- https://support.huawei.com/enterprise/en/doc/EDOC1100346775/6fcebae5/network-management
