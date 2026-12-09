---
title: 蓝海卓越计费管理系统 /agent_setstate.php SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 蓝海卓越计费管理系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uhh0yUGRAV94hRE6hDHCLQKheFBEmUekZCBZYnWad5L36xqqtMXegrfQ9X7TYU5T5CErKpK6lBCa0qeXrqpyxGBx__0kORwgZMWftfzO9yhg3yGLwURHAC2tYkK6BQ
references: []
---

# 蓝海卓越计费管理系统 /agent_setstate.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uhh0yUGRAV94hRE6hDHCLQKheFBEmUekZCBZYnWad5L36xqqtMXegrfQ9X7TYU5T5CErKpK6lBCa0qeXrqpyxGBx__0kORwgZMWftfzO9yhg3yGLwURHAC2tYkK6BQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：蓝海卓越计费管理系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

蓝海卓越计费管理系统是一套以实现网络运营为基础，增强全局安全为中心，提高管理效率为目的的网络安全运营管理系统，提供“高安全、可运营、易管理”的运营管理体验，基于标准的RADIUS协议开发，它不仅支持PPPOE和WEB认证计费，还支持802.1X接入控制技术，与其他厂商支持相应标准的产品兼容，结合蓝海卓越的PPPOE服务器网关，可提供更加丰富的功能。，另外，友好的Web访问管理的方式，为用户提供更好用、易用的方式，更贴心的使用形式。蓝海卓越计费管理系统 agent_setstate.php 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL 注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
