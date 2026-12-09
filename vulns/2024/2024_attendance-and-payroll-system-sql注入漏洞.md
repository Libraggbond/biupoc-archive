---
title: Attendance and Payroll System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Attendance and Payroll System
published: '2024-10-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/02nj58I90KlBNTRsJ2XQnknL93TPR1KT7y5U2_b5JiH1JoBXS_XuzxCObr0lUGazBLVpY0mK9PZlU1MyvZrrwFzO0-o-0Q
references: []
---

# Attendance and Payroll System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/02nj58I90KlBNTRsJ2XQnknL93TPR1KT7y5U2_b5JiH1JoBXS_XuzxCObr0lUGazBLVpY0mK9PZlU1MyvZrrwFzO0-o-0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Attendance and Payroll System
- **收录日期**：2024-10-29
- **PoC 状态**：Not yet public

## 描述

Attendance and Payroll System是oretnom23个人开发者的一个使用 PHP/MySQLi 源代码的考勤和工资系统。 Attendance and Payroll System 1.0版本存在SQL注入漏洞，该漏洞源于/admin/overtime_row.php页面中的id参数包含一个SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
