---
title: Jumpserver 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: fit2cloud
product: Jumpserver
published: '2023-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3aObmOSG3uG6a9LNKyqYysxIeG_h2kOwTLwyjjfTkTdGiCv5bMtjjVDiyOUpoM-UhDRCfBFlC4U
references:
- https://stack.chaitin.com/vuldb/detail/8df213ff-4c31-448f-a546-033ffc6a2330
---

# Jumpserver 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3aObmOSG3uG6a9LNKyqYysxIeG_h2kOwTLwyjjfTkTdGiCv5bMtjjVDiyOUpoM-UhDRCfBFlC4U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Jumpserver
- **收录日期**：2023-09-26
- **PoC 状态**：Not yet public

## 描述

Jumpserver是中国杭州飞致云信息科技有限公司的一款开源堡垒机。 JumpServer 存在信息泄露漏洞，该漏洞源于将随机数种子暴露给 API 造成的，可能会允许重放随机生成的验证码，从而导致密码重置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8df213ff-4c31-448f-a546-033ffc6a2330
