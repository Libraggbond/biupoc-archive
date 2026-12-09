---
title: 联想 Filez 企业网盘鉴权绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 联想Filez企业网盘
published: '2025-07-29 16:04:08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DhahUwU7fQEnIhLxZwZS5VJ-saZXgrjcHpbH3oJNFptHMz8prsT6wMt3uvD-IhgyfS9B4pCgWEqbHILyOBjK5XfTQDq3EQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-73276
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-73283
- https://avd.aliyun.com/detail?id=AVD-2021-898196
- https://avd.aliyun.com/detail?id=AVD-2021-898204
- https://www.ddpoc.com/DVB-2024-7507.html
---

# 联想 Filez 企业网盘鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DhahUwU7fQEnIhLxZwZS5VJ-saZXgrjcHpbH3oJNFptHMz8prsT6wMt3uvD-IhgyfS9B4pCgWEqbHILyOBjK5XfTQDq3EQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：联想Filez企业网盘
- **收录日期**：2025-07-29 16:04:08
- **PoC 状态**：Not yet public

## 描述

该漏洞位于 Filez 企业网盘产品的第三方对接模块，该模块中的 jwt 接口用于第三方系统用户通过单点登录的方式访问企业网盘。漏洞允许攻击者通过伪造jwtoken 访问 jwt 接口获取用户 session，访问企业网盘内的数据。影响版本：Filez 企业网盘的 V5、V5.1、V6、V6.1、V2020 版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-73276
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-73283
- https://avd.aliyun.com/detail?id=AVD-2021-898196
- https://avd.aliyun.com/detail?id=AVD-2021-898204
- https://www.ddpoc.com/DVB-2024-7507.html
