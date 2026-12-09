---
title: 浪潮GSP企业管理软件 xtdysrv.asmx 存在命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 浪潮
product: 浪潮GSP企业管理软件
published: '2024-07-29 16:46:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4jd09RkL-nbZMMOqHSVPaPUU9bv7LNSZUGUIPynqmRoIuCcwc4NgMfWwBHKvAqVQdhFb8oZYQbvLINQC7CYexD0xhUDpyRexBU7_N2U837sA0cAEk31R56MZaVE
references:
- https://stack.chaitin.com/vuldb/detail/b5da0749-7f72-4ff9-981d-c17980283d20
---

# 浪潮GSP企业管理软件 xtdysrv.asmx 存在命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4jd09RkL-nbZMMOqHSVPaPUU9bv7LNSZUGUIPynqmRoIuCcwc4NgMfWwBHKvAqVQdhFb8oZYQbvLINQC7CYexD0xhUDpyRexBU7_N2U837sA0cAEk31R56MZaVE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：浪潮GSP企业管理软件
- **收录日期**：2024-07-29 16:46:53
- **PoC 状态**：Not yet public

## 描述

浪潮GSP企业管理软件的 xtdysrv.asmx 接口存在远程代码执行漏洞。攻击者可以通过构造特定的SOAP请求在目标系统上执行任意命令，从而获得系统的完全控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b5da0749-7f72-4ff9-981d-c17980283d20
