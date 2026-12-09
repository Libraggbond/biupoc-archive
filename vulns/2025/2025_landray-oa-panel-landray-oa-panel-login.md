---
title: 'landray-oa-panel: Landray OA Panel Login'
cve: ''
severity: 低危
type: ''
vendor: landray
product: 蓝凌EKP
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/landray-oa-panel.yaml
biupoc_url: https://poc.biu.life/ti/vIPNeCkgoA1lE6P424pJFWSvK2hh1wCcQWA7caCFE3WsrhltaNVmyg0ltmqoLgI-ZVJTUjDMODOL
references:
- https://www.landray.com.cn/
- https://www.landray.com.cn/en
- https://open.landray.com.cn/web/
- http://www.landgroup.cn:8088/oa/
- https://lic.landray.com.cn/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/landray-oa-datajson-rce.yaml
- https://developer.aliyun.com/article/1218806
- https://www.landray.com.cn/about
- https://github.com/midisec/pocsuite-poc/blob/main/pocs/landray_oa_rce.py
---

# landray-oa-panel: Landray OA Panel Login

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vIPNeCkgoA1lE6P424pJFWSvK2hh1wCcQWA7caCFE3WsrhltaNVmyg0ltmqoLgI-ZVJTUjDMODOL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：蓝凌EKP
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

app="Landray-OA系统"

## PoC

```yaml
id: landray-oa-panel

info:
  name: Landray OA Panel Login
  author: YanYun
  severity: info
  verified: true
  description: |-
    app="Landray-OA系统"
  tags: landray,oa,panel,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /login.jsp
    expression: response.status == 200 && response.body.bcontains(b'lui_login_input_username') && response.body.bcontains(b'lui_login_input_password')
expression: r0()
```

独立文件：[`pocs/2025/2025_landray-oa-panel-landray-oa-panel-login.yaml`](../../pocs/2025/2025_landray-oa-panel-landray-oa-panel-login.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/landray-oa-panel.yaml
- https://www.landray.com.cn/
- https://www.landray.com.cn/en
- https://open.landray.com.cn/web/
- http://www.landgroup.cn:8088/oa/
- https://lic.landray.com.cn/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/landray-oa-datajson-rce.yaml
- https://developer.aliyun.com/article/1218806
- https://www.landray.com.cn/about
- https://github.com/midisec/pocsuite-poc/blob/main/pocs/landray_oa_rce.py
