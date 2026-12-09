---
title: IBM BladeCenter 固件BPET48L多个跨站脚本攻击漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IBM BladeCenter
published: '2010-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zVGxPcUirQZLFlEXK2vlKR6S2le2DM3MOn0yPmSZofwW-Pdm_WdawGbNbwl7QPeSwMpz7Dc-ftdih1hOrEzjuc893xKqSEqrd4-iC854M7ME8qsUa-w
references: []
---

# IBM BladeCenter 固件BPET48L多个跨站脚本攻击漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zVGxPcUirQZLFlEXK2vlKR6S2le2DM3MOn0yPmSZofwW-Pdm_WdawGbNbwl7QPeSwMpz7Dc-ftdih1hOrEzjuc893xKqSEqrd4-iC854M7ME8qsUa-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IBM BladeCenter
- **收录日期**：2010-07-08
- **PoC 状态**：Not yet public

## 描述

具有高级管理模块(AMM)固件BPET48L，可能还有4.7之前版本以及5.0版本的IBM BladeCenter存在多个跨站脚本攻击漏洞(XSS)。远程攻击者可以借助(1)INDEX或者(2)private/cindefn.php中IPADDR参数，(3)private/power_management_policy_options.php中domain参数，(4)private/pm_temp.php或者(5)private/power_module.php中的slot参数，(6)private/blade_leds.php中WEBINDEX参数，或者(7)private/ipmi_bladestatus.php中SLOT参数注入任意的web脚本或者HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
