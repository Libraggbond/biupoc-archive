---
title: Tplay-cms 存在前台upload任意文件上传
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: Tplay
published: '2025-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X5-qg99JsWh5u9YImDmLNm3o_SfvzdQFMU27EMVNUFWonLHYA-68qhDO7JzEYR7asg-_dQGyuiaIZZ05B7N7f2u3Gnq4xK-yEA
references:
- https://www.ddpoc.com/DVB-2025-8948.html
---

# Tplay-cms 存在前台upload任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X5-qg99JsWh5u9YImDmLNm3o_SfvzdQFMU27EMVNUFWonLHYA-68qhDO7JzEYR7asg-_dQGyuiaIZZ05B7N7f2u3Gnq4xK-yEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：Tplay
- **收录日期**：2025-03-11
- **PoC 状态**：Not yet public

## 描述

Tplay是一款基于ThinkPHP5.0.13 + layui2.2.45 + Mysql开发的后台管理框架,tplaycms前台由于存在鉴权方面存在疏漏，导致了可未授权访问，从而通过/admin/common/upload接口进行任意文件上传

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8948.html
