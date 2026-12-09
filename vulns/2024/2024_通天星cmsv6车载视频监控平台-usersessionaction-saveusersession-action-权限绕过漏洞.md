---
title: 通天星CMSV6车载视频监控平台 UserSessionAction_saveUserSession.action 权限绕过漏洞
cve: ''
severity: 高危
type: HW-2024,权限绕过
vendor: ''
product: 通天星CMSV6
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IMa3AsP3fh-kj-ihAyXqNee0mRjbmNUxKYYre28kQzq2h3_uC4OlQUT4knaCtBkR4EW8rG325NZ39TU7kDZuM8KPHfDHfIIBo8a8c5TlhXBnuTV6wJMUT5M5epbEqcxE-FFdwxayS925d1qo4S3km5l2
references: []
---

# 通天星CMSV6车载视频监控平台 UserSessionAction_saveUserSession.action 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IMa3AsP3fh-kj-ihAyXqNee0mRjbmNUxKYYre28kQzq2h3_uC4OlQUT4knaCtBkR4EW8rG325NZ39TU7kDZuM8KPHfDHfIIBo8a8c5TlhXBnuTV6wJMUT5M5epbEqcxE-FFdwxayS925d1qo4S3km5l2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2024,权限绕过
- **影响产品**：通天星CMSV6
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载定位监控平台拥有以位置服务、无线3G4G视频传输、云存储服务为核心的研发团队，专注于为定位、无线视频终端产品提供平台服务，通天星CMSV6产品覆盖车载录像机、单兵录像机、网络监控摄像机、行驶记录仪等产品的视频综合平台。其UserSessionAction_saveUserSession.action接口处，存在SESSION伪造漏洞，未经授权的攻击者可以伪造SESSION，进行SESSION的相关利用，获取账户密码，登录后台，从而造成危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
