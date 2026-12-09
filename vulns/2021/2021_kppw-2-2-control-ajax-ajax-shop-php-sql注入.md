---
title: KPPW 2.2 /control/ajax/ajax_shop.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: KPPW
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J_KyKEQCha809WuT5OoOvN_WTRGwuTUtrpSEHGMkBXyF2knsJMaY5OHY4hjH-zcDm3PpGuKUEdEjns5ObNaK4ugr9w
references:
- https://www.ddpoc.com/DVB-2021-1854.html
---

# KPPW 2.2 /control/ajax/ajax_shop.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J_KyKEQCha809WuT5OoOvN_WTRGwuTUtrpSEHGMkBXyF2knsJMaY5OHY4hjH-zcDm3PpGuKUEdEjns5ObNaK4ugr9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：KPPW
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】KPPW 【涉及版本】2.2 【漏洞描述】该系统/control/ajax/ajax_shop.php文件存的shop_id参数在sql注入漏洞，被SQL注入后可能导致网页被篡改；数据被篡改；核心数据被窃取；数据库所在服务器被攻击变成傀儡主机等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1854.html
