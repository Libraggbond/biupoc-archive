---
title: 泛微OA /api/hrm/secondarypwd/checkPassword 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 泛微
product: 泛微OA
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F17TLNSldXmt92avXfIR_znV4H5HdWDbb4dlKFcwYwp89M7yBSAZTIjO9eiPyK_3YMLvQTCkhHMlUWjndC17XczWAqCPTpBqjfyjj4PXfdz8uSnVFuZhbS2Z4SPydGl2
references:
- https://www.secevery.com/toBugInfo?id=1859490663307722753
- https://stack.chaitin.com/vuldb/detail/c58fdb8f-6131-4944-81a2-2fda32b7f26c
- https://www.gm7.org/archives/102074
---

# 泛微OA /api/hrm/secondarypwd/checkPassword 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F17TLNSldXmt92avXfIR_znV4H5HdWDbb4dlKFcwYwp89M7yBSAZTIjO9eiPyK_3YMLvQTCkhHMlUWjndC17XczWAqCPTpBqjfyjj4PXfdz8uSnVFuZhbS2Z4SPydGl2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：泛微OA
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1859490663307722753
- https://stack.chaitin.com/vuldb/detail/c58fdb8f-6131-4944-81a2-2fda32b7f26c
- https://www.gm7.org/archives/102074
