---
title: D-Link dir系列路由器-密码读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: d-link
product: D-Link
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sd4hjM07VcsAna8g3bdMtRCbrYrsUUHq4dKh8cB-mk1JsUeOlTwFa72KGuCUOKXwqnJk1JoX7byWzoXWQKT96tiYNmoHaM8
references:
- https://www.ddpoc.com/DVB-2021-880.html
---

# D-Link dir系列路由器-密码读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sd4hjM07VcsAna8g3bdMtRCbrYrsUUHq4dKh8cB-mk1JsUeOlTwFa72KGuCUOKXwqnJk1JoX7byWzoXWQKT96tiYNmoHaM8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：D-Link
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】D-link 【涉及版本】Dir系列 【漏洞描述】 当管理员登录到设备时会触发全局变量：$ authorized_group> =1。远程攻击者可以使用这个全局变量绕过安全检查，并使用它来读取任意文件，获取管理员账号密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-880.html
