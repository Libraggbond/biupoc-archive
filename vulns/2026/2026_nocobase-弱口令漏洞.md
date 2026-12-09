---
title: NocoBase 弱口令漏洞
cve: ''
severity: 中危
type: 弱口令
vendor: nocobase
product: NocoBase
published: '2026-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Dbu3F_6rDYBYpKqfpNwJWKLFzknSSac5e6daF25wVRD8LUQAniYN-GTZPZ4va_cuSg
references:
- https://pentest-tools.com/vulnerabilities-exploits/nocobase-default-login_27061
- https://v2.docs.nocobase.com/security/guide
- https://forum.nocobase.com/t/nocobase-security-recommendations-and-best-practices-suspicious-activity/8704
- https://github.com/nocobase/nocobase
- https://www.nocobase.com/
---

# NocoBase 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dbu3F_6rDYBYpKqfpNwJWKLFzknSSac5e6daF25wVRD8LUQAniYN-GTZPZ4va_cuSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：NocoBase
- **收录日期**：2026-04-08
- **PoC 状态**：Not yet public

## 描述

该平台在初始化安装、默认部署、容器快速启动场景下，会自动生成 /使用内置默认超级管理员账户，且默认密码强度极低、未强制要求用户修改初始密码，攻击者可直接使用默认弱口令登录系统后台，获取平台最高管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/nocobase-default-login_27061
- https://v2.docs.nocobase.com/security/guide
- https://forum.nocobase.com/t/nocobase-security-recommendations-and-best-practices-suspicious-activity/8704
- https://github.com/nocobase/nocobase
- https://www.nocobase.com/
