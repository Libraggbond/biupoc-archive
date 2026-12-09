---
title: ZKTeco-百傲瑞达安防管理系统平台 /authLicenseAction!getLicenseInfo.do 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: ''
published: '2026-09-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BJ96zXO8evvB9hRwAJ0PJHvOZ3aVLNEG_sgw-72akMeUwHNvZOUwnXWwiRP5qTKtJ0S5U9iLgI3mNzdzUDXNPX6QBNF0X3vpTRsvoXtowkREGpSMcJ4ecRlzvWy4CPs60tA1n3pJVuDzvm_GPOewng5faa5uevuI2QCo
references:
- https://gobysec.net/updates#
---

# ZKTeco-百傲瑞达安防管理系统平台 /authLicenseAction!getLicenseInfo.do 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BJ96zXO8evvB9hRwAJ0PJHvOZ3aVLNEG_sgw-72akMeUwHNvZOUwnXWwiRP5qTKtJ0S5U9iLgI3mNzdzUDXNPX6QBNF0X3vpTRsvoXtowkREGpSMcJ4ecRlzvWy4CPs60tA1n3pJVuDzvm_GPOewng5faa5uevuI2QCo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **收录日期**：2026-09-29
- **PoC 状态**：Not yet public

## 描述

ZKTeco 百傲瑞达安防管理系统平台是 ZKTeco 推出的门禁安防综合管理平台，提供门禁控制、人员权限管理与安防设备统一管理能力，广泛应用于园区、楼宇与政企安防场景。其 2.3.15 及之前版本的 /authLicenseAction!getLicenseInfo.do 接口在调试处理流程中对提交的表达式缺少安全限制，未认证攻击者可提交可控 OGNL 表达式触发表达式注入，并扩大为服务端代码执行，完全控制目标服务器。公开复现材料完整，厂商未发布官方安全公告。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
