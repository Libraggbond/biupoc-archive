---
title: 用友NC ICustomerExportToCrmService 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-10-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vjLwePqLdP716191YwNmHnGcCkFNQj_56sTJDM3fPT_Mu5TG9zAtfdGe7o9eExmN3zsIZMVbhsVIFrFxmWfimQAYZD9vAbL3e2vrYesVw1d2gaKIbJiWq4FTaw
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
---

# 用友NC ICustomerExportToCrmService 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vjLwePqLdP716191YwNmHnGcCkFNQj_56sTJDM3fPT_Mu5TG9zAtfdGe7o9eExmN3zsIZMVbhsVIFrFxmWfimQAYZD9vAbL3e2vrYesVw1d2gaKIbJiWq4FTaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-10-30
- **PoC 状态**：Not yet public

## 描述

用友nc /uapws/service/nc.itf.bd.crm.ICustomerExportToCrmService sql注入，攻击者可以获取数据库信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
