---
title: WeRSS /api/v1/wx/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: WeRSS
published: '2026-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GzCp-hX7AScRJ9QCg6-I4dWHi91C8HA2ulkzsJZiPramZxPJne6SI2-d1vDEGsQ_dVfqvhROULMLfeH_mNUUy-F2q0S_Jrz_lQ
references:
- https://www.cnblogs.com/SH-xuliang/p/19511499
- https://zhuanlan.zhihu.com/p/1995876751998460538
- https://post.smzdm.com/p/a8wg8mon
- https://developer.cloud.tencent.com/article/2619492
- https://wemprss.shaomingbo.com/api/docs
- https://github.com/rachelos/we-mp-rss
---

# WeRSS /api/v1/wx/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GzCp-hX7AScRJ9QCg6-I4dWHi91C8HA2ulkzsJZiPramZxPJne6SI2-d1vDEGsQ_dVfqvhROULMLfeH_mNUUy-F2q0S_Jrz_lQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：WeRSS
- **收录日期**：2026-02-25
- **PoC 状态**：Not yet public

## 描述

WeRSS 系统在 /api/v1/wx/auth/login 接口存在默认口令漏洞。系统默认内置账号（如 admin）使用弱口令或默认密码（如 admin@123），且在部署后未强制修改。攻击者可通过构造登录请求直接使用默认凭据进行身份认证，成功获取系统访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/SH-xuliang/p/19511499
- https://zhuanlan.zhihu.com/p/1995876751998460538
- https://post.smzdm.com/p/a8wg8mon
- https://developer.cloud.tencent.com/article/2619492
- https://wemprss.shaomingbo.com/api/docs
- https://github.com/rachelos/we-mp-rss
