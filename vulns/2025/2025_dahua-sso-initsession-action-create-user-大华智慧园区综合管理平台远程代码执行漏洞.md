---
title: 'dahua-sso-initsession-action-create-user: 大华智慧园区综合管理平台远程代码执行漏洞'
cve: ''
severity: 高危
type: ''
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mpF-ULpjmpaCNYXsPmIyPHPZWuiKEMZmgCg2xNfM3cL9qPezYRi712Pv104MBo3wCDl5gt27ZVC22HABgdxWMeDoaI837yV4V9yxoMKWt6j-RWgdumFcEiEIvP_7HHkb6RSP7tp26Nuoy2LEcsp4biOv8a209grXaf8GDTMtkT2u
references:
- https://github.com/0xf4n9x/DaHuaWPMSinitSessionRCE
- https://blog.nsfocus.net/dahua/
- https://x.threatbook.com/v5/article?threatInfoID=46450
- https://stack.chaitin.com/techblog/detail/103
- https://bbs.chaitin.cn/topic/458
---

# dahua-sso-initsession-action-create-user: 大华智慧园区综合管理平台远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mpF-ULpjmpaCNYXsPmIyPHPZWuiKEMZmgCg2xNfM3cL9qPezYRi712Pv104MBo3wCDl5gt27ZVC22HABgdxWMeDoaI837yV4V9yxoMKWt6j-RWgdumFcEiEIvP_7HHkb6RSP7tp26Nuoy2LEcsp4biOv8a209grXaf8GDTMtkT2u) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

大华智慧园区综合管理平台在处理用户请求数据的过程中，没有足够的检查和过滤，可能导致恶意用户执行任意代码。FOFA: body="/WPMS"header_string = "hauc"

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0xf4n9x/DaHuaWPMSinitSessionRCE
- https://blog.nsfocus.net/dahua/
- https://x.threatbook.com/v5/article?threatInfoID=46450
- https://stack.chaitin.com/techblog/detail/103
- https://bbs.chaitin.cn/topic/458
