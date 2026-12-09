---
title: GbSip /api/Admin/Login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: GbSip
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nRQ_vI0I174_LuijTmdI64AgNaHnHxlrwPFZtUMheI5pFaLDvyIg5IKIk3TGToiCxjEaUfWBCoahzgoE5j7InavyvUY
references:
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2898390.html
- https://zhuanlan.zhihu.com/p/4249525215
---

# GbSip /api/Admin/Login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nRQ_vI0I174_LuijTmdI64AgNaHnHxlrwPFZtUMheI5pFaLDvyIg5IKIk3TGToiCxjEaUfWBCoahzgoE5j7InavyvUY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：GbSip
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

GbSip是frangoteam公司推出的基于Web的SCADA/HMI可视化平台，支持实时数据监控、报警管理、趋势分析、仪表盘配置等功能，广泛应用于工业自动化控制与物联网可视化领域。GbSip /api/Admin/Login 接口存在默认口令漏洞，攻击者可利用默认凭据登录系统获取管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2898390.html
- https://zhuanlan.zhihu.com/p/4249525215
