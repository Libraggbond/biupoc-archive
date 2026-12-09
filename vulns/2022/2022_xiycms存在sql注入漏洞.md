---
title: xiycms存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: xiycms
published: '2022-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MvsiCmiNPteRPW7uMY8U8Izhbj4OafNliHeFd0kBCCTd5vCSMxY3ossUbAN7HdoT6-x2016f
references:
- https://www.ddpoc.com/DVB-2022-3501.html
---

# xiycms存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MvsiCmiNPteRPW7uMY8U8Izhbj4OafNliHeFd0kBCCTd5vCSMxY3ossUbAN7HdoT6-x2016f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：xiycms
- **收录日期**：2022-03-21
- **PoC 状态**：Not yet public

## 描述

西又科技有限公司xiycms search.html页面参数过滤不当，导致存在SQL注入漏洞，可利用该漏洞获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3501.html
