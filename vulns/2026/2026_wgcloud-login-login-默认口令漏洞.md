---
title: WGCLOUD /login/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: WGCLOUD
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cx_6wEppgFAnEiNqlaMjOhhMhu6W9tHi1H_gvCONSQinYBU98wzcoaXr_o-wPsSHTBPEB_Xgzmo5vZOK
references:
- https://mvip.tophant.com/detail/1900471374850428928
- https://support.huaweicloud.com/wgcloud-ctf/ctf-wgcloud.pdf
- https://www.wgstart.com/help/wgcloud.pdf
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tianshiyeben/wgcloud/releases
---

# WGCLOUD /login/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cx_6wEppgFAnEiNqlaMjOhhMhu6W9tHi1H_gvCONSQinYBU98wzcoaXr_o-wPsSHTBPEB_Xgzmo5vZOK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：WGCLOUD
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

WGCLOUD是一款开源的运维监控平台，采用服务端+代理端架构设计，支持服务器监控、应用监控、数据库监控、网络设备监控等多种监控场景。该产品提供丰富的监控指标和告警机制，支持自定义监控项和告警规则，广泛应用于企业IT运维、云计算平台、数据中心等场景，帮助运维人员实时掌握系统运行状态。WGCLOUD /login/login 接口存在默认口令漏洞，攻击者可利用默认凭据登录管理后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mvip.tophant.com/detail/1900471374850428928
- https://support.huaweicloud.com/wgcloud-ctf/ctf-wgcloud.pdf
- https://www.wgstart.com/help/wgcloud.pdf
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/tianshiyeben/wgcloud/releases
