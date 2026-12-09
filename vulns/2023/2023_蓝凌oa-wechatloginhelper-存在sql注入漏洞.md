---
title: 蓝凌OA WechatLoginHelper 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: landray
product: 蓝凌EKP
published: '2023-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b7SLK_SahHLB1ikXWDMzlc7q8o0SMYiQZT9mZH7Fn9Ao8PFKCRi2CNQLXgtxJNJQwczNs3oGP4A8INeLYnD4p53GvOW9vO1g2QpI
references:
- https://stack.chaitin.com/vuldb/detail/95e6336a-705c-4a71-a847-a0509fde7afe
---

# 蓝凌OA WechatLoginHelper 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b7SLK_SahHLB1ikXWDMzlc7q8o0SMYiQZT9mZH7Fn9Ao8PFKCRi2CNQLXgtxJNJQwczNs3oGP4A8INeLYnD4p53GvOW9vO1g2QpI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝凌EKP
- **收录日期**：2023-09-01
- **PoC 状态**：Not yet public

## 描述

蓝凌是国内知名的大平台OA服务商和国内领先的知识管理解决方案提供商。蓝凌OA WechatLoginHelper接口存在SQL注入漏洞。未经授权的攻击者可以利用该漏洞获取数据库数据，造成敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/95e6336a-705c-4a71-a847-a0509fde7afe
