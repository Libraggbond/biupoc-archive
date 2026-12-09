---
title: 金斗云 HKMP智慧商业软件 /queryPrintTemplate SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 金斗云HKMP智慧商业软件
published: '2024-09-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1-1n13Eoo9DFmA6fxmSCTjyhf9aUbyRXbDPLP4wgMpl0TdkuFQmjIPuh_j3BZSvyvO4rhqa_QqEDAY5g-RoHsUXSuzd9_HkZUpJ92kH6Dsf9M3TiWoWvITUYQPWXeAhO
references: []
---

# 金斗云 HKMP智慧商业软件 /queryPrintTemplate SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1-1n13Eoo9DFmA6fxmSCTjyhf9aUbyRXbDPLP4wgMpl0TdkuFQmjIPuh_j3BZSvyvO4rhqa_QqEDAY5g-RoHsUXSuzd9_HkZUpJ92kH6Dsf9M3TiWoWvITUYQPWXeAhO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金斗云HKMP智慧商业软件
- **收录日期**：2024-09-06
- **PoC 状态**：Not yet public

## 描述

金斗云智慧商业软件是一款功能强大、易于使用的智慧管理系统，通过智能化的管理工具，帮助企业实现高效经营、优化流程、降低成本，并提升客户体验。金斗云 HKMP智慧商业软件&nbsp;queryPrintTemplate 接口存在SQL注入漏洞，未经身份验证的远程攻击者可利用漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
