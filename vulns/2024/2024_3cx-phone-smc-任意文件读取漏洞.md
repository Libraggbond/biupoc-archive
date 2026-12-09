---
title: 3CX Phone SMC 任意文件读取漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: ''
product: 3CX Phone
published: '2024-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3NF1gdE0tQiNvYO-zAOFg4T9Nk-yfgCYGs4Ufr9OI_h9VtM1Zg9eO610z7eEw87QzBjQWox_FWcEzmRGsvYx5x4
references: []
---

# 3CX Phone SMC 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3NF1gdE0tQiNvYO-zAOFg4T9Nk-yfgCYGs4Ufr9OI_h9VtM1Zg9eO610z7eEw87QzBjQWox_FWcEzmRGsvYx5x4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：3CX Phone
- **收录日期**：2024-07-24
- **PoC 状态**：Not yet public

## 描述

3CX Management Console 存在本地文件包含漏洞，该漏洞可以通过读取配置文件进而得到网站管理员、网站数据库等的用户名和密码，从而会进一步控制网站。文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
