---
title: 章管家 /api/personSeal/UserCreateService 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过,HW-2025
vendor: ''
product: 章管家
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/raBMIDvkLQqJ4WiRJxjPKXC3Ev3TtY8MP7H7PcZKdVwwmuNlW9Nh934H64coQZp9lD8LsUW6_pFmdO7Oe8kyo9IKtZGse_xYAxkXM-pHKW7lLGcbMaFzvJ4
references:
- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/3624538.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- http://16hangbo.com/jsrz/956.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://cn-sec.com/archives/3167951.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
---

# 章管家 /api/personSeal/UserCreateService 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/raBMIDvkLQqJ4WiRJxjPKXC3Ev3TtY8MP7H7PcZKdVwwmuNlW9Nh934H64coQZp9lD8LsUW6_pFmdO7Oe8kyo9IKtZGse_xYAxkXM-pHKW7lLGcbMaFzvJ4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过,HW-2025
- **影响产品**：章管家
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

章管家是一款用于管理和控制公章使用的系统，提供公章外借管理、防私盖等功能。章管家 /api/personSeal/UserCreateService 接口存在任意用户添加漏洞，攻击者可利用该漏洞在系统中创建任意用户，可能导致系统被非法访问和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5892.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/3624538.html
- https://stack.chaitin.com/techblog/detail/180
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- http://16hangbo.com/jsrz/956.html
- https://zhuanlan.zhihu.com/p/4249525215
- https://cn-sec.com/archives/3167951.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
