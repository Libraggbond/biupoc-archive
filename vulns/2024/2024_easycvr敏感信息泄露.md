---
title: EasyCVR敏感信息泄露
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: EasyCVR
published: '2024-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jtt8D841phni8XoHc8UgV_UOgRZgwEyzblHrHIezp50bjwpQDDH8-jw5NsywrcosTPM
references:
- https://www.ddpoc.com/DVB-2024-6177.html
---

# EasyCVR敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jtt8D841phni8XoHc8UgV_UOgRZgwEyzblHrHIezp50bjwpQDDH8-jw5NsywrcosTPM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：EasyCVR
- **收录日期**：2024-02-21
- **PoC 状态**：Not yet public

## 描述

EasyCVR智能边缘网关是TSINGSEE青犀视频旗下一款软硬一体的产品，可提供多协议的设备接入、采集、AI智能检测、处理、分发等服务。通过对视频监控场景中的人、车、物等进行AI检测与抓拍，对异常情况进行智能提醒和通知，可广泛应用于安防监控、智能检测、通行核验等场景。该系统存在信息泄漏洞，攻击者可以获取敏感信息直接登录后台，进行非法操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6177.html
