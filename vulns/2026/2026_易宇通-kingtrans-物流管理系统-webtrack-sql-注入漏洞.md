---
title: 易宇通 KingTrans 物流管理系统 /WebTrack SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 易宇通KingTrans
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5xRmo2Ajz2nkzfFMfTooe9KmHX7TvPZN-noxiZe4ORrdB_hCuiA2Qfl93cYC9Meks9e2HOMRmeFMEC-vzX_s1mlGJe-Wd63Ovo6wRjRFev1da2cGwRmVvocRc2s
references:
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-089551
- https://avd.aliyun.com/detail?id=AVD-2021-895191
---

# 易宇通 KingTrans 物流管理系统 /WebTrack SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5xRmo2Ajz2nkzfFMfTooe9KmHX7TvPZN-noxiZe4ORrdB_hCuiA2Qfl93cYC9Meks9e2HOMRmeFMEC-vzX_s1mlGJe-Wd63Ovo6wRjRFev1da2cGwRmVvocRc2s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：易宇通KingTrans
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

易宇通 KingTrans 物流管理系统是一款专业的物流管理系统，提供物流运输、仓储管理等功能。该系统的 /WebTrack 接口存在 SQL 时间盲注漏洞，攻击者可通过构造恶意 SQL 语句直接拼接至后台 SQL 查询语句中执行，无需登录即可利用该漏洞，可实现数据库信息窃取、数据篡改、权限提升等操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-089551
- https://avd.aliyun.com/detail?id=AVD-2021-895191
