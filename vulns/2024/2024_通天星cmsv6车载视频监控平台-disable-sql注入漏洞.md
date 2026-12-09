---
title: 通天星CMSV6车载视频监控平台 disable SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 通天星CMSV6车载视频监控平台
published: '2024-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o6EG782edYufpcaTQGpeqKN69KB97-eMUOcI6TMCKpxmol8yB0qTwQ2Ot77M3wXjJn-npP0Hn19ysphYSSvJD0fGDSW-UaIGtl9sXYztfODUVuomXWoo-5s
references: []
---

# 通天星CMSV6车载视频监控平台 disable SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o6EG782edYufpcaTQGpeqKN69KB97-eMUOcI6TMCKpxmol8yB0qTwQ2Ot77M3wXjJn-npP0Hn19ysphYSSvJD0fGDSW-UaIGtl9sXYztfODUVuomXWoo-5s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通天星CMSV6车载视频监控平台
- **收录日期**：2024-07-22
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载视频监控平台存在一个SQL注入漏洞。攻击者可以通过在特定的GET请求中注入恶意SQL代码，利用该漏洞对数据库执行任意SQL操作。漏洞存在于/edu_security_officer/disable;downloadLogger.action接口，攻击者可以在ids参数中注入SQL语句，导致数据库执行时间延迟，从而确认SQL注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
