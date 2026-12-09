---
title: motionEye /login/ 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,AI
vendor: motioneye_project
product: motionEye
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eWnxYpyjNQb4zRl7g0q2PSils-cYT0TR3vB7a25Qj__bWjPV8riAi2kFWxP9FPQ6LnPbIdkOFwKv0FhNclLT
references:
- https://github.com/motioneye-project/motioneye/issues/2292
- https://pizzapower.me/2022/02/17/motioneye-config-info-disclosure/
- https://pizzapower.me/2021/10/09/self-hosted-security-part-1-motioneye/
- https://www.cvedetails.com/cve/CVE-2022-25568/
- https://advisories.gitlab.com/pkg/pypi/motioneye/CVE-2022-25568/
- https://github.com/motioneye-project/motioneye/issues/695
- https://www.exploit-db.com/exploits/52481
- https://avd.aliyun.com/detail?id=AVD-2022-25568
---

# motionEye /login/ 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eWnxYpyjNQb4zRl7g0q2PSils-cYT0TR3vB7a25Qj__bWjPV8riAi2kFWxP9FPQ6LnPbIdkOFwKv0FhNclLT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,AI
- **影响产品**：motionEye
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

motionEye 是一个开源的视频监控管理系统，广泛用于家庭和小型企业的安全监控。该系统存在默认口令漏洞，攻击者可以利用默认凭证登录系统并获取管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/motioneye-project/motioneye/issues/2292
- https://pizzapower.me/2022/02/17/motioneye-config-info-disclosure/
- https://pizzapower.me/2021/10/09/self-hosted-security-part-1-motioneye/
- https://www.cvedetails.com/cve/CVE-2022-25568/
- https://advisories.gitlab.com/pkg/pypi/motioneye/CVE-2022-25568/
- https://github.com/motioneye-project/motioneye/issues/695
- https://www.exploit-db.com/exploits/52481
- https://avd.aliyun.com/detail?id=AVD-2022-25568
