---
title: PhotoPrism未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: photoprism
product: PhotoPrism
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/03pnmG2ZqN-sS_pEglCa8ysBkSTRGo24QoyqMNPbq39C5XGhupPy_PlFWIqHM5s2QxEu7oGPwPWd4A
references:
- https://ddpoc.com/DVB-2025-9587.html
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauthenticated-exposure_29105
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
---

# PhotoPrism未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/03pnmG2ZqN-sS_pEglCa8ysBkSTRGo24QoyqMNPbq39C5XGhupPy_PlFWIqHM5s2QxEu7oGPwPWd4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：PhotoPrism
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

该程序无需身份验证即可访问的实例，这可能会暴露敏感的用户数据和照片。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9587.html
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauth-access_27293
- https://pentest-tools.com/vulnerabilities-exploits/photoprism-unauthenticated-exposure_29105
- https://cve.imfht.com/poc_detail/6640b49f02278c58bd52f23f67ed40e45d7987a2?lang=en
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/photoprism-unauth-exposure.yaml
