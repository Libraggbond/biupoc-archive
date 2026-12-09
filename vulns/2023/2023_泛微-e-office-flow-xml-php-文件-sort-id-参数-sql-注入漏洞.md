---
title: 泛微 E-office flow_xml.php 文件 SORT_ID 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-office
published: '2023-09-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YuY6MHV0bBoH8GfTcVnfDK0x2bwfTJ2fBQ-pZwbb_R03DBgG305RZI9s7aa_xpa8nLzuV_bsvjbKj0IHph2P0S-OL0VZ0KJRiY3iKnoo0bGgSZR3HyRkU4T7ghhy4g
references:
- https://gobysec.net/updates#Weaver
---

# 泛微 E-office flow_xml.php 文件 SORT_ID 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YuY6MHV0bBoH8GfTcVnfDK0x2bwfTJ2fBQ-pZwbb_R03DBgG305RZI9s7aa_xpa8nLzuV_bsvjbKj0IHph2P0S-OL0VZ0KJRiY3iKnoo0bGgSZR3HyRkU4T7ghhy4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-office
- **收录日期**：2023-09-22
- **PoC 状态**：Not yet public

## 描述

泛微 E-Office 是面向中小型组织推出的 OA 产品，由泛微网络科技股份有限公司开发。泛微 E-office 在 flow_xml.php 存在SQL注入漏洞，攻击者可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
