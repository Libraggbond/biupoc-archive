---
title: 数字通指尖云平台-智慧政务 /payslip/search/index/userid/time/time SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: ''
product: 数字通指尖云平台
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PAXA0-67ghfNHC-Z4JWnjMFBkWXUxv9WyrhvRJ9PzRNL6J5w1DE_i3OZx6GdGcj8yTbnw120kgbGSk-U1qHM2_VP9rNY5rHUApMzT5-lSmzeUWl-vf1DgGm1iO_8LpNer-qB567qvoVd2gjUmDf6kJnPjFe2RA
references: []
---

# 数字通指尖云平台-智慧政务 /payslip/search/index/userid/time/time SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PAXA0-67ghfNHC-Z4JWnjMFBkWXUxv9WyrhvRJ9PzRNL6J5w1DE_i3OZx6GdGcj8yTbnw120kgbGSk-U1qHM2_VP9rNY5rHUApMzT5-lSmzeUWl-vf1DgGm1iO_8LpNer-qB567qvoVd2gjUmDf6kJnPjFe2RA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：数字通指尖云平台
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

数字通 云平台 智慧政务产品是基于云计算、大数据、人工智能等先进技术，为政府部门量身定制的智能化办公系统。该系统旨在提高政府部门的办公效率、协同能力和信息资源共享水平，推动电子政务向更高层次发展。数字通云平台 智慧政务PayslipUser 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
