---
title: 理正企业综合管理系统 /CustomExp.ashx 接口 SQL存在注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2023
vendor: ''
product: 理正企业综合管理系统
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u4iJ8VmrMJwTlVhhlLIn5Rn0ePbhH8k_hcBjUdxQFkDbACLt8GYqxC7PtDcI9GEdIuH-J25kHlCW9fFR2gbDS0pawThLaMoKRgcdk0fr2M-_BF-o8kc36zbXV536IfXTDl7Wu-5E
references:
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5889.html
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
---

# 理正企业综合管理系统 /CustomExp.ashx 接口 SQL存在注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u4iJ8VmrMJwTlVhhlLIn5Rn0ePbhH8k_hcBjUdxQFkDbACLt8GYqxC7PtDcI9GEdIuH-J25kHlCW9fFR2gbDS0pawThLaMoKRgcdk0fr2M-_BF-o8kc36zbXV536IfXTDl7Wu-5E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2023
- **影响产品**：理正企业综合管理系统
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

理立正设计企业信息化服务为设计院、工程公司、业主、施工企业、监理企业等勘察工程建设企业提供服务。攻击者除了利用SQL注入漏洞获取数据库中的信息（如管理员后台密码、站点用户个人信息）外，甚至可以在高权限的情况下向服务器写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5889.html
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
