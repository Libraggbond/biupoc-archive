---
title: 亿赛通电子文档安全管理系统 /getAllUsers 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露,HW-2024
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XNPglESZzv5GuGwR-NSoc-xuUGYrUIhTG3BoJjPsgIgtb0ek5gBrcZMZiTNV-kslqptSx-GUWgDNFRg_ykPvB3JhgZZA_BJh36JvvOOZ315-u9FMzQD9AhcoCmXMeLxzUac
references: []
---

# 亿赛通电子文档安全管理系统 /getAllUsers 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XNPglESZzv5GuGwR-NSoc-xuUGYrUIhTG3BoJjPsgIgtb0ek5gBrcZMZiTNV-kslqptSx-GUWgDNFRg_ykPvB3JhgZZA_BJh36JvvOOZ315-u9FMzQD9AhcoCmXMeLxzUac) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,HW-2024
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统（简称：CDG）是一款电子文档安全加密软件，该系统利用驱动层透明加密技术，通过对电子文档的加密保护，防止内部员工泄密和外部人员非法窃取企业核心重要数据资产，对电子文档进行全生命周期防护，实现电子文档的数据安全。&nbsp;亿赛通电子文档安全管理系统 /CDGServer3/openapi/getAllUsers 接口处存在信息泄露漏洞，未经身份验证的远程攻击者可利用此漏洞获取后台账号密码等敏感信息，进一步MD5解密即可登录后台，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
