---
title: Juniper SRX防火墙PHP环境变量操作漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: JuniperSRX防火墙
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YZ__LxyXOHTVOjNC6Q7MolDjbM1wYdhO7KEWU6oA9UjVJr1PEsfULjvuQGhpyZE6slVUDNoICavG9gqCniA8ncK92Fb9P59zMEc
references:
- https://www.ddpoc.com/DVB-2023-5210.html
---

# Juniper SRX防火墙PHP环境变量操作漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YZ__LxyXOHTVOjNC6Q7MolDjbM1wYdhO7KEWU6oA9UjVJr1PEsfULjvuQGhpyZE6slVUDNoICavG9gqCniA8ncK92Fb9P59zMEc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：JuniperSRX防火墙
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

Juniper Networks JunosOS的J-Web中存在PHP外部变量修改漏洞，使未经身份验证的基于网络的攻击者能够远程执行代码。攻击者可以使用精心编制的设置变量PHPRC的请求来修改PHP执行环境，从而允许代码的注入和执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5210.html
