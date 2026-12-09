---
title: 预拌砼综合管理系统clsUser.GetData存在敏感信息泄露
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: 预拌砼综合管理系统
published: '2026-03-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h3O62Z13lri8Yi6Y7l0IFc62pdZUWvX0uuTR28p8S7TdB7lYaidx8Do0vuoYfdhBCii_ZpUsxzEjvODtCqVCkRGxRTTA2Uvo8YtAad93t5oKPDBWSv06sM-k-gJf
references:
- https://ddpoc.com/DVB-2026-10923.html
- https://www.ddpoc.com/DVB-2026-10923.html
- https://ddpoc.com/DVB-2026-10922.html
- https://www.ddpoc.com/DVB-2026-10752.html
- https://www.ddpoc.com/DVB-2026-10921.html
---

# 预拌砼综合管理系统clsUser.GetData存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h3O62Z13lri8Yi6Y7l0IFc62pdZUWvX0uuTR28p8S7TdB7lYaidx8Do0vuoYfdhBCii_ZpUsxzEjvODtCqVCkRGxRTTA2Uvo8YtAad93t5oKPDBWSv06sM-k-gJf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：预拌砼综合管理系统
- **收录日期**：2026-03-08
- **PoC 状态**：Not yet public

## 描述

在预拌砼综合管理系统中，clsUser.GetData方法存在未经严格校验和脱敏处理的问题，可能将用户敏感数据账号密码直接暴露给未经授权的请求，进而攻击者可以获取应用权限，登录web应用系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10923.html
- https://www.ddpoc.com/DVB-2026-10923.html
- https://ddpoc.com/DVB-2026-10922.html
- https://www.ddpoc.com/DVB-2026-10752.html
- https://www.ddpoc.com/DVB-2026-10921.html
