---
title: OrangeHRM ‘sortField’参数SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: OrangeHRM
published: '2012-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5RLRF7frx_83Grd7Mk_GXReiI0i-Xna-XdLRfF0oUUHixws47QydFKgIJ1dkQiIwBbAxRVkgOh-_bwy5t43nvnbUFBx4tcoh_Q
references: []
---

# OrangeHRM ‘sortField’参数SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5RLRF7frx_83Grd7Mk_GXReiI0i-Xna-XdLRfF0oUUHixws47QydFKgIJ1dkQiIwBbAxRVkgOh-_bwy5t43nvnbUFBx4tcoh_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：OrangeHRM
- **收录日期**：2012-12-04
- **PoC 状态**：Not yet public

## 描述

OrangeHRM是美国OrangeHRM公司的一套全面的人力资源管理系统（HRM）。该系统支持雇员资料管理、员工自服务、考勤等。 OrangeHRM中的sortField参数中存在SQL注入漏洞，该漏洞源于对用户提供的数据使用SQL查询之前没有充分的验证。攻击者利用该漏洞控制应用程序，访问或修改数据，或利用底层数据库中潜在的漏洞。OrangeHRM 2.7.1-rc.1版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
