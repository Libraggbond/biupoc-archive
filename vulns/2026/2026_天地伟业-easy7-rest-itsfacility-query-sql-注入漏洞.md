---
title: 天地伟业 /Easy7/rest/itsFacility/query SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 天地伟业
product: 天地伟业
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IyjSTIoe-NTyCDW67Shw4oSUw24ihy8CRIf2mDdI1RxibFV9EqJ6GjUuu2GiA80g7PWQ_7jFTszzvU3loCLI6egYzqfb0i2LFuNBbnzg7AjA-pQqh-A
references:
- http://zone.ci/secarticles/wx/539234.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-3818/
- https://www.cve.org/CVERecord?id=CVE-2026-9465
- https://security.zone.ci/e/tags/?tagname=rest
- https://mp.weixin.qq.com/s/rNx3yX6gGluZl3kS4J-T5g
- http://zone.ci/secarticles/wx/537913.html
- https://cve.imfht.com/detail/CVE-2026-4287?lang=en
- http://zone.ci/secarticles/wx/535413.html
- https://cn-sec.com/archives/tag/easy7-rest-inquestroom-queryroomconfigs
- https://cn-sec.com/archives/5017899.html
- https://cn-sec.com/archives/5203763.html
- https://cn-sec.com/archives/5229615.html
- https://zone.ci/secarticles/wx/481266.html
---

# 天地伟业 /Easy7/rest/itsFacility/query SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IyjSTIoe-NTyCDW67Shw4oSUw24ihy8CRIf2mDdI1RxibFV9EqJ6GjUuu2GiA80g7PWQ_7jFTszzvU3loCLI6egYzqfb0i2LFuNBbnzg7AjA-pQqh-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天地伟业
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7是一款视频监控管理软件系统，广泛应用于安防监控领域，提供视频管理、设备控制、报警处理等功能。其/Easy7/rest/itsFacility/query接口因未对用户输入进行充分过滤，存在SQL注入漏洞。攻击者可通过构造恶意SQL语句获取数据库中的敏感信息，如监控配置、用户凭证等，进而影响视频监控系统的正常运行和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://zone.ci/secarticles/wx/539234.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-3818/
- https://www.cve.org/CVERecord?id=CVE-2026-9465
- https://security.zone.ci/e/tags/?tagname=rest
- https://mp.weixin.qq.com/s/rNx3yX6gGluZl3kS4J-T5g
- http://zone.ci/secarticles/wx/537913.html
- https://cve.imfht.com/detail/CVE-2026-4287?lang=en
- http://zone.ci/secarticles/wx/535413.html
- https://cn-sec.com/archives/tag/easy7-rest-inquestroom-queryroomconfigs
- https://cn-sec.com/archives/5017899.html
- https://cn-sec.com/archives/5203763.html
- https://cn-sec.com/archives/5229615.html
- https://zone.ci/secarticles/wx/481266.html
