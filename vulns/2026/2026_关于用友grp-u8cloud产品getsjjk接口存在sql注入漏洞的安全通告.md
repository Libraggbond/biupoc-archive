---
title: 关于用友GRP-U8Cloud产品getSjjk接口存在SQL注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: ''
published: '2026-10-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t5wkwbJa1nQWuy3FBx4TPqv50WMNMlQWaeBYs99d8K4gkCqg-_AYB9-N6EOz3XUBH_fuj9AlzBR3YHnYjTpqm44JX0g4hRG2sudeuaMq4zk-c1Vm79ZWR9bZWNPuPjS_-G6cctmy5QXg
references:
- https://security.yonyou.com/#/noticeInfo?id=
---

# 关于用友GRP-U8Cloud产品getSjjk接口存在SQL注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t5wkwbJa1nQWuy3FBx4TPqv50WMNMlQWaeBYs99d8K4gkCqg-_AYB9-N6EOz3XUBH_fuj9AlzBR3YHnYjTpqm44JX0g4hRG2sudeuaMq4zk-c1Vm79ZWR9bZWNPuPjS_-G6cctmy5QXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-10-21
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8Cloud产品下getSjjk接口存在SQL注入漏洞，攻击者通过匿名请求，并构造请求参数，通过返回信息可获取项目的某些用户信息，存在安全风险。通过改造本功能，杜绝无token请求，校验token是否有效且在有效期，并对注入点进行预编译以及请对求请求字符特殊字符的过滤，解决以上的命令执行漏洞，降低相关的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=
