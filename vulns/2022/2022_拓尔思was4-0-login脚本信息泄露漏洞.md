---
title: 拓尔思WAS4.0 Login脚本信息泄露漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: 拓尔思WAS
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gG-zbA8dOKkU-pnR0L2ABQ5RwPBdGfA2pRbJHJ0TD1eKTnx9OudRnC7sBYl5kaw99wJBqLBbuZ2-BycEZ50W3FKmIxEdOyW3
references:
- https://stack.chaitin.com/vuldb/detail/08b766c1-147c-4730-8904-20bb92202386
---

# 拓尔思WAS4.0 Login脚本信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gG-zbA8dOKkU-pnR0L2ABQ5RwPBdGfA2pRbJHJ0TD1eKTnx9OudRnC7sBYl5kaw99wJBqLBbuZ2-BycEZ50W3FKmIxEdOyW3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：拓尔思WAS
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

拓尔思内容发布应用服务器是一款国产信息资源发布系统。 该系统Login脚本存在漏洞，攻击者无需身份验证即可通过构造畸形POST请求，越权访问WEB-INF文件夹中信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/08b766c1-147c-4730-8904-20bb92202386
