---
title: 万户OA /senddocument_import.jsp 接口存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 万户
product: 万户OA
published: '2023-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ufj8QM5wxoAfHDUgJQpieD-CTbn5ZPajWwVr-SX4bIaJRXl7i2U8Rkd-oOu8XvyZ3mwe7GMdZd59A4FQFB741FPbCGdztHoeDahtlCphsw680k2eanOqK3EI594H4zE5WQ
references:
- https://stack.chaitin.com/vuldb/detail/76f7a59b-bb6f-48d5-8e0e-de279d56f401
---

# 万户OA /senddocument_import.jsp 接口存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ufj8QM5wxoAfHDUgJQpieD-CTbn5ZPajWwVr-SX4bIaJRXl7i2U8Rkd-oOu8XvyZ3mwe7GMdZd59A4FQFB741FPbCGdztHoeDahtlCphsw680k2eanOqK3EI594H4zE5WQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：万户OA
- **收录日期**：2023-09-02
- **PoC 状态**：Not yet public

## 描述

万户OA是万户网络技术有限公司OA设计的一款软件。他涵盖了共同办公、信息充分关系、各种业务系统的综合共同办公平台。万户ezOFFICE 协同管理平台senddocument_import.jsp存在;鉴权绕过并且可以上传任意文件，攻击者可上传恶意木马获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/76f7a59b-bb6f-48d5-8e0e-de279d56f401
