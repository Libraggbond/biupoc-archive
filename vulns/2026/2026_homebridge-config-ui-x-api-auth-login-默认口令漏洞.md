---
title: Homebridge Config UI X /api/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: Homebridge Config UI X
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/scWmFbEkDn7QaYw0kKmR3OYcXNHmHc47QXLE42T3Xxsio4CuNVm2rJbfZNfJqzKAbfACiRU2o_gE7hlnfqtuVgWyZ5EYsz6fwKtH6bmN54m7bWi_
references:
- https://pentest-tools.com/vulnerabilities-exploits/homebridge-default-admin-credentials_29078
- https://cloud.projectdiscovery.io/?template=homebridge-default-login
- https://tripla.dk/2020/09/08/homebridge-config-ui-x-default-creds-authenticated-cmd-exec-and-lfi/
- https://github.com/homebridge/homebridge-config-ui-x/wiki/Manual-Configuration/80278d74542990320a25d416a691f44015a4d4ba
- https://www.npmjs.com/package/homebridge-config-ui-x
- https://github.com/homebridge/homebridge-config-ui-x/issues/20
- https://github.com/oznu/homebridge-config-ui-x/issues/310
- https://classic.yarnpkg.com/en/package/homebridge-config-ui-x
---

# Homebridge Config UI X /api/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/scWmFbEkDn7QaYw0kKmR3OYcXNHmHc47QXLE42T3Xxsio4CuNVm2rJbfZNfJqzKAbfACiRU2o_gE7hlnfqtuVgWyZ5EYsz6fwKtH6bmN54m7bWi_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Homebridge Config UI X
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Homebridge 是一个广受欢迎的开源软件，允许非 HomeKit 认证的设备接入苹果的 HomeKit 智能家居生态系统。其官方 Web 管理界面 Homebridge Config UI X 为插件安装、配置编辑和系统监控提供了便捷操作。该漏洞源于该管理界面在安装后使用固定的默认管理员凭据（admin:admin），且未强制要求用户在首次使用时修改。攻击者无需任何前置条件即可利用此默认凭据直接登录管理后台，从而获得对 Homebridge 实例的完全控制权限，包括管理所有已连接的智能家居配件、安装/卸载任意插件、修改服务器核心配置，甚至可能进一步控制家庭智能设备。鉴于该漏洞利用门槛极低，可直接导致家庭隐私和物理安全受到严重威胁，建议所有使用 Homebridge 的用户立即检查并修改默认密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/homebridge-default-admin-credentials_29078
- https://cloud.projectdiscovery.io/?template=homebridge-default-login
- https://tripla.dk/2020/09/08/homebridge-config-ui-x-default-creds-authenticated-cmd-exec-and-lfi/
- https://github.com/homebridge/homebridge-config-ui-x/wiki/Manual-Configuration/80278d74542990320a25d416a691f44015a4d4ba
- https://www.npmjs.com/package/homebridge-config-ui-x
- https://github.com/homebridge/homebridge-config-ui-x/issues/20
- https://github.com/oznu/homebridge-config-ui-x/issues/310
- https://classic.yarnpkg.com/en/package/homebridge-config-ui-x
