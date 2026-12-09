---
title: 畅捷CRM /lead/leadhiddenvalue.php/getlist SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 畅捷CRM
published: '2026-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OuTOoWFvpYkw6oCdyVdJ7uy9930vsmgKpnhcQdZKE8-SzdkHoLtkFS38RK9n3BkHn9Tsn9aDZgdQVeGnwu_yLn2Ng5bUIWQu5hhrdIWT_p6FdA
references:
- https://gobysec.net/updates#
---

# 畅捷CRM /lead/leadhiddenvalue.php/getlist SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OuTOoWFvpYkw6oCdyVdJ7uy9930vsmgKpnhcQdZKE8-SzdkHoLtkFS38RK9n3BkHn9Tsn9aDZgdQVeGnwu_yLn2Ng5bUIWQu5hhrdIWT_p6FdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：畅捷CRM
- **收录日期**：2026-07-03
- **PoC 状态**：Not yet public

## 描述

畅捷CRM是用友畅捷通信息技术股份有限公司推出的一款面向中小企业的客户关系管理软件，提供客户管理、销售管理、商机管理、合同管理等核心功能，帮助企业实现客户资源的集中管理和销售流程的数字化管理，广泛应用于制造业、服务业、贸易业等行业的中小企业客户管理场景。畅捷CRM lead/leadhiddenvalue.php/getlist 接口存在SQL时间盲注漏洞，攻击者可通过构造恶意SQL请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
