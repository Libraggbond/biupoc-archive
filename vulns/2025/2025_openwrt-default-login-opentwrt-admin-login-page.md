---
title: 'openwrt-default-login: Opentwrt - Admin Login Page'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Openwrt
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/default-pwd/openwrt-default-login.yaml
biupoc_url: https://poc.biu.life/ti/lMoCq7_XM8Qpeu5MiryjK-woOmxdGbVHNsnpWMlp6rYQdBwXMwLMp2aF--_JztWxdDnTrdMJMrdD3qz1VuuV_apBrPu8
references:
- https://openwrt.org/docs/guide-quick-start/walkthrough_login
- https://openwrt.org/docs/guide-quick-start/starterfaq
- https://forum.openwrt.org/t/cant-access-by-default-username/249268
- https://support.linksys.com/kb/article/223-en/?section_id=175
- https://router-network.com/openwrt-router-login
- https://router-network.com/openwrt/openwrt
- https://github.com/openwrt/luci/issues/5268
- https://openwrt.org/docs/guide-quick-start/sshadministration
---

# openwrt-default-login: Opentwrt - Admin Login Page

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lMoCq7_XM8Qpeu5MiryjK-woOmxdGbVHNsnpWMlp6rYQdBwXMwLMp2aF--_JztWxdDnTrdMJMrdD3qz1VuuV_apBrPu8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Openwrt
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Opentwrt admin login page was discovered.shodan: http.title:"OpenWrt - LuCI"

## PoC

```yaml
id: openwrt-default-login

info:
  name: Opentwrt - Admin Login Page
  author: For3stCo1d
  severity: high
  verified: true
  description: |-
    An Opentwrt admin login page was discovered.
    shodan: http.title:"OpenWrt - LuCI"
  reference:
    - https://forum.archive.openwrt.org/viewtopic.php?id=16611
  tags: default-login,openwrt
  created: 2023/06/24

rules:
  r0:
    request:
      method: GET
      path: /cgi-bin/luci
    expression: response.raw.bcontains(b'cgi-bin/luci/admin/system/admin')
expression: r0()
```

独立文件：[`pocs/2025/2025_openwrt-default-login-opentwrt-admin-login-page.yaml`](../../pocs/2025/2025_openwrt-default-login-opentwrt-admin-login-page.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/default-pwd/openwrt-default-login.yaml
- https://openwrt.org/docs/guide-quick-start/walkthrough_login
- https://openwrt.org/docs/guide-quick-start/starterfaq
- https://forum.openwrt.org/t/cant-access-by-default-username/249268
- https://support.linksys.com/kb/article/223-en/?section_id=175
- https://router-network.com/openwrt-router-login
- https://router-network.com/openwrt/openwrt
- https://github.com/openwrt/luci/issues/5268
- https://openwrt.org/docs/guide-quick-start/sshadministration
