---
title: 用友NC /ebvp/register/qrySubPurchaseOrgByParentPk SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025,盲注
vendor: 用友
product: 用友NC
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1WgOmvJv1vwMuOG2ptTnBIeiyQV7s5ait55YOy4js2-YJCrEB4461Pt3FtXgy7ADG1fVR9IzIZEO9seuzzcUPJ9dMDyOs1BhMhd1HWhJHkt0Y-lJdvRAtOXTsYx-
references:
- https://mrxn.net/jswz/yonyou-nc-ebvp-register-qrySubPurchaseOrgByParentPk-sqli.html
- http://7dian.us/cves/9013e2a0.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/kk12-30/2025hvv
- https://www.tutusec.com/author/3/page/4?orderby=comment_count&tab=post&status=publish
- https://mrxn.net/page/18
- https://www.cnblogs.com/0day-li/p/19007070
---

# 用友NC /ebvp/register/qrySubPurchaseOrgByParentPk SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1WgOmvJv1vwMuOG2ptTnBIeiyQV7s5ait55YOy4js2-YJCrEB4461Pt3FtXgy7ADG1fVR9IzIZEO9seuzzcUPJ9dMDyOs1BhMhd1HWhJHkt0Y-lJdvRAtOXTsYx-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025,盲注
- **影响产品**：用友NC
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

用友NC系统的/ebvp/register/qrySubPurchaseOrgByParentPk接口存在SQL时间盲注漏洞，攻击者可通过构造含DBMS_PIPE.RECEIVE_MESSAGE的恶意pk_group参数，利用响应时间差执行时间盲注，窃取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-ebvp-register-qrySubPurchaseOrgByParentPk-sqli.html
- http://7dian.us/cves/9013e2a0.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/kk12-30/2025hvv
- https://www.tutusec.com/author/3/page/4?orderby=comment_count&tab=post&status=publish
- https://mrxn.net/page/18
- https://www.cnblogs.com/0day-li/p/19007070
