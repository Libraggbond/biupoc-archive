---
title: 关于用友GRP-U8Cloud产品(yrule/xxx)接口存在命令执行漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LoL6bFScjzTtPUwsavBUYAU86dzqRwxOUx77PbjeB4-FLbUrLBDdP8OFs_Qh9j7OJk3oGWZBCcfreWxi9Qp-BUhPd85q1o346GJ8roZhuguOuzIkmaXeJVIJMIX04UOFkv-FPbYt4NM_l66yQHTJcg
references:
- https://cn-sec.com/archives/4512741.html
- https://cn-sec.com/archives/4512940.html
- https://cn-sec.com/archives/4514844.html
- https://cn-sec.com/archives/4590381.html
- https://www.ufida168.com/case_detail/2985.html
- https://security.yonyou.com/#/patchInfo?identifier=9695976d67dd4786badf91df6cb6578c
- https://cn-sec.com/archives/4783357.html
---

# 关于用友GRP-U8Cloud产品(yrule/xxx)接口存在命令执行漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LoL6bFScjzTtPUwsavBUYAU86dzqRwxOUx77PbjeB4-FLbUrLBDdP8OFs_Qh9j7OJk3oGWZBCcfreWxi9Qp-BUhPd85q1o346GJ8roZhuguOuzIkmaXeJVIJMIX04UOFkv-FPbYt4NM_l66yQHTJcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

GRP-U8Cloud产品下yrule下xxx接口存在命令执行漏洞，攻击者通过伪造的拼接入参，可以获得一定范围内的服务器权限，存在安全风险。更新本通告安全补丁后，通过增加权限校验，仅允许合法用户访问相关接口功能，并且对接口进行包含特殊字符的过滤，仅允许程序功能需要的合法功能通过。以此解决此漏洞的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4512741.html
- https://cn-sec.com/archives/4512940.html
- https://cn-sec.com/archives/4514844.html
- https://cn-sec.com/archives/4590381.html
- https://www.ufida168.com/case_detail/2985.html
- https://security.yonyou.com/#/patchInfo?identifier=9695976d67dd4786badf91df6cb6578c
- https://cn-sec.com/archives/4783357.html
