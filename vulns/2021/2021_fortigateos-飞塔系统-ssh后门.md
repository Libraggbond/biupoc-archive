---
title: FortiGateOS(飞塔系统)SSH后门
cve: ''
severity: 中危
type: 后门
vendor: ''
product: FortiGateOS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xHgV9JVtSzvtvAot717psuio0lFx72Xr6KMx1TvZCnl0erMllNTvoPrNCYRHBwQY8jDgiEQUnRpZuJFkdw
references:
- https://www.ddpoc.com/DVB-2021-2058.html
---

# FortiGateOS(飞塔系统)SSH后门

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xHgV9JVtSzvtvAot717psuio0lFx72Xr6KMx1TvZCnl0erMllNTvoPrNCYRHBwQY8jDgiEQUnRpZuJFkdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：后门
- **影响产品**：FortiGateOS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

FortiGate(飞塔防火墙)采用ASIC加速的UTM解决方案,可以有效地防御网络层和内容层的攻击。FortiGate解决方案能够发现和消除多层的攻击,比如病毒、蠕虫、入侵、以及Web恶意内容等等实时的应用,而不会导致网络性能下降。国外安全研究员在twiter上爆料FortiGate防火墙存在一个后门,攻击者可以通过这个后门直接获取防火墙控制权限。只有后门账户Fortimanager_Access登陆ssh会返回一串随机数，这串随机数可在custom_handler函数里面生成auth成功登陆防火墙设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2058.html
