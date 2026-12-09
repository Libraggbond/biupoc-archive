---
title: siteproxy 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: ''
product: siteproxy
published: '2023-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4HZT7msuyhUPcqpw7xuv2yh8jOREZlRyJ-L4PAi0ooFvBNrET73LmJ2suLMv0CbCmstNbcg
references:
- https://stack.chaitin.com/vuldb/detail/9d1264ce-4551-49bf-a97d-aa209b7c3b03
---

# siteproxy 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4HZT7msuyhUPcqpw7xuv2yh8jOREZlRyJ-L4PAi0ooFvBNrET73LmJ2suLMv0CbCmstNbcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：siteproxy
- **收录日期**：2023-04-07
- **PoC 状态**：Not yet public

## 描述

siteproxy是netptop个人开发者的一个反向代理。 siteproxy v1.0版本存在安全漏洞，该漏洞源于组件 index.js 存在路径遍历问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9d1264ce-4551-49bf-a97d-aa209b7c3b03
