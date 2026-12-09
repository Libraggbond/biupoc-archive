---
title: 扁鹊飞救智能急救与质控系统 GetMonitorList 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 扁鹊飞救智能急救与质控系统
published: '2025-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pdl5uVo04O5-ptwkx5HsMmidsoMDO5IrVqlZO7Zv17voG6LSER9MNcOAdWLH8zL7ObUrwXwG4S2hc4_EhBxECQGmcTBZPzq3nNsjI9rET_TCvz5YskA59EkgIRWlbaMD4385Iq2TOw
references:
- https://www.ddpoc.com/DVB-2025-9553.html
- https://cn-sec.com/archives/4742545.html
- https://www.wlaqsys.com/archives/12590
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/chainreactors/picker/issues/1070
---

# 扁鹊飞救智能急救与质控系统 GetMonitorList 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pdl5uVo04O5-ptwkx5HsMmidsoMDO5IrVqlZO7Zv17voG6LSER9MNcOAdWLH8zL7ObUrwXwG4S2hc4_EhBxECQGmcTBZPzq3nNsjI9rET_TCvz5YskA59EkgIRWlbaMD4385Iq2TOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：扁鹊飞救智能急救与质控系统
- **收录日期**：2025-07-07
- **PoC 状态**：Not yet public

## 描述

扁鹊飞救智能急救与质控系统GetMonitorList存在SQL注入漏洞，攻击者可通过构造恶意输入参数在数据库查询中执行非授权SQL指令，可能导致敏感医疗数据泄露、系统权限绕过或数据库服务瘫痪。该漏洞源于未对用户输入的参数进行充分过滤或预编译处理，使得攻击者可利用动态拼接的SQL语句实施注入攻击，威胁系统安全性和患者隐私保护

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9553.html
- https://cn-sec.com/archives/4742545.html
- https://www.wlaqsys.com/archives/12590
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://github.com/chainreactors/picker/issues/1070
