---
title: 关于用友A++V8系列产品aebf模块逻辑缺陷及未授权访问漏洞的安全公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友A++
published: '2025-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AN0cZWh93--nEDMyjLEeU9DkrTsBVkIMfNKt6aoYeKxlM2SndvlFnm4na32KAtriR5W2HQLHl4XMuU6mlRCwgGnm3dkdE9MC5q7HckJaii-Z7oWO9TMOdeFdLDbTcqDPvi5pW74HYiO4eXpU7DSrff7F3AZl
references:
- https://www.ufida168.com/case_detail/4105.html
- https://www.ufida168.com/case_detail/4059.html
- https://www.ufida168.com/support/1595245675881263104-40-10.html
---

# 关于用友A++V8系列产品aebf模块逻辑缺陷及未授权访问漏洞的安全公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AN0cZWh93--nEDMyjLEeU9DkrTsBVkIMfNKt6aoYeKxlM2SndvlFnm4na32KAtriR5W2HQLHl4XMuU6mlRCwgGnm3dkdE9MC5q7HckJaii-Z7oWO9TMOdeFdLDbTcqDPvi5pW74HYiO4eXpU7DSrff7F3AZl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友A++
- **收录日期**：2025-06-12
- **PoC 状态**：Not yet public

## 描述

<span style="color: rgb(96, 98, 102);">用友政务公司获知财务云V8系统</span>aebf模块<span style="color: rgb(96, 98, 102);">接口</span>存在逻辑缺陷及未授权访问漏洞<span style="color: rgb(96, 98, 102);">，</span>通过构造<span style="color: rgb(96, 98, 102);">Cookie</span>信息及相关请求数据<span style="color: rgb(96, 98, 102);">可绕过身份认证，获取平台数据，</span>造成信息泄露。团队第一时间组织人员进行响应,对此次系统存在的漏洞进行整改及修复，通过对接口的授权信息进行校验及对cookie完整性进行校验等，对所有接口请求进行拦截，校验cookie信息是否完整、合法，从而判定请求是否有效，阻止随意篡改和伪造身份认证信息获取平台数据。需更新最新的安全漏洞补丁解决上述漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4105.html
- https://www.ufida168.com/case_detail/4059.html
- https://www.ufida168.com/support/1595245675881263104-40-10.html
