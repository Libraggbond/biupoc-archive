---
title: 斐讯路由器 /js/forbidView.js 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: 斐讯路由器
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0_CDErL7SbZ-fVgwFdIeJKNgtuujYx97Gj4Ni6xpIBKEP60mujhW6BhxNs5_F5MQArghAmeDgTMEkmDw1Pf-eNs_VtNJtL_0opsReMJlDl4_LUq1CQQo_PcJLg
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-075432
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-075432
---

# 斐讯路由器 /js/forbidView.js 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0_CDErL7SbZ-fVgwFdIeJKNgtuujYx97Gj4Ni6xpIBKEP60mujhW6BhxNs5_F5MQArghAmeDgTMEkmDw1Pf-eNs_VtNJtL_0opsReMJlDl4_LUq1CQQo_PcJLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：斐讯路由器
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

斐讯等多款路由器信息泄漏，forbidView.js页面泄露路由器用户名和密码 黑客可利用泄露的密码直接登陆后台，做增删改查等恶意操作，甚至控制整个设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-075432
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-075432
