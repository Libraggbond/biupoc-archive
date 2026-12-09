---
title: 中科商软云连ERP /admin/session!ajaxList.action 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: ''
published: '2026-09-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P7OKSLw1YO7BT07fNvxGHwilSIztvFeOiLQrZe8vUfjLLFCAcvnQWg5uHRGIp80BAyV9PeTKmot0aas9AQ_eyyn6NQkVNmzmUCgJECXVWskp52pgxc5quXUS4eYp8-y8AbbWrkI
references:
- https://gobysec.net/updates#
---

# 中科商软云连ERP /admin/session!ajaxList.action 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P7OKSLw1YO7BT07fNvxGHwilSIztvFeOiLQrZe8vUfjLLFCAcvnQWg5uHRGIp80BAyV9PeTKmot0aas9AQ_eyyn6NQkVNmzmUCgJECXVWskp52pgxc5quXUS4eYp8-y8AbbWrkI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **收录日期**：2026-09-29
- **PoC 状态**：Not yet public

## 描述

中科商软云连ERP是中科商软推出的企业资源计划管理系统，提供采购、销售、仓储、供应链等企业管理与电商业务能力，广泛应用于贸易与零售流通行业。其 /admin/session!ajaxList.action 后台接口存在未授权访问漏洞，未认证攻击者可直接调用该后台接口，获取管理员会话列表等敏感后台数据，造成会话凭据泄露并为后续接管后台提供条件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
