---
title: D-Link DCS-960L HNAP LoginPassword 认证绕过漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: d-link
product: D-Link DCS-960L
published: '2023-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bANt2nFizq4Nzz5IOnjTkqae0WRqJenIOqYX14Al-hqSC1tKaaoWsaEqxyh36i7_KgFPyUwVSpESxJcJneQCIl7tI5hyxBgJ2m7SQ3Yg5eQ
references:
- https://gobysec.net/updates#D-Link
---

# D-Link DCS-960L HNAP LoginPassword 认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bANt2nFizq4Nzz5IOnjTkqae0WRqJenIOqYX14Al-hqSC1tKaaoWsaEqxyh36i7_KgFPyUwVSpESxJcJneQCIl7tI5hyxBgJ2m7SQ3Yg5eQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：D-Link DCS-960L
- **收录日期**：2023-06-01
- **PoC 状态**：Not yet public

## 描述

D-Link DCS-960L是中国台湾友讯（D-Link）公司的一款网络摄像头产品。D-Link DCS-960L 在处理 HNAP 登录请求时，对于参数 LoginPassword 的处理逻辑错误，攻击者可以构造特殊的登录请求实现登录验证绕过。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#D-Link
