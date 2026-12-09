---
title: 大华智慧园区综合管理平台 /admin/login_updateUserAdmOnlineStat SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2026-11-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g6hXalVfhKM7_MEyVe0Vx_FjLBL49q2R_OEDOlKPrccuj5F29eHoWT-4flGpVj1O0VuAat7o3RoekmJm269RiO7Rt37q5piWX4eQBu-gvPfsGYf4z4Zyu7KI7lSZ1fbINwd8_OrxlJLOUkMriECqpcvrpI02
references:
- https://gobysec.net/updates#
---

# 大华智慧园区综合管理平台 /admin/login_updateUserAdmOnlineStat SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g6hXalVfhKM7_MEyVe0Vx_FjLBL49q2R_OEDOlKPrccuj5F29eHoWT-4flGpVj1O0VuAat7o3RoekmJm269RiO7Rt37q5piWX4eQBu-gvPfsGYf4z4Zyu7KI7lSZ1fbINwd8_OrxlJLOUkMriECqpcvrpI02) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2026-11-12
- **PoC 状态**：Not yet public

## 描述

大华智慧园区综合管理平台是浙江大华技术面向产业园区、工业园区与校园园区推出的综合安防与运营管理平台，提供通行管理、视频监控、访客与园区业务数据的统一管理能力。其管理员在线状态更新接口 /admin/login_updateUserAdmOnlineStat.action 虽位于 /admin 路径下但不校验登录状态，loginName 参数未做特殊字符过滤与转义即被拼接进数据库更新语句，未认证攻击者可构造报错注入语句借 EXTRACTVALUE 的 XPATH 语法错误回显数据库版本、账号与业务数据，厂商尚未针对该接口发布独立修复版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
