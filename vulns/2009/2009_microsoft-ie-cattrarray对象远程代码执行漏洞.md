---
title: Microsoft IE CAttrArray对象远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft IE
published: '2009-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z5bMf1vpAvx7u4ju5Q2uyOCkeUJqN2_VZBzfLprYIsDkbRVq_fGxGEakPGeCz_8l3I2hWW4jeHGRK5J_xZKL2GHfe3Q5ZP0O8u2L618nXZE
references:
- https://stack.chaitin.com/vuldb/detail/c20b76e1-52c1-49a7-841c-0fa2b078fe77
---

# Microsoft IE CAttrArray对象远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z5bMf1vpAvx7u4ju5Q2uyOCkeUJqN2_VZBzfLprYIsDkbRVq_fGxGEakPGeCz_8l3I2hWW4jeHGRK5J_xZKL2GHfe3Q5ZP0O8u2L618nXZE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IE
- **收录日期**：2009-12-10
- **PoC 状态**：Not yet public

## 描述

Internet Explorer是Windows操作系统中默认捆绑的WEB浏览器。 IE在解除CAttrArray对象的循环引用时存在内存破坏漏洞。如果关闭网页之前释放了CAttrArray对象，IE在解除分配循环指针期间会访问已释放的内存，这可能导致以当前登录用户的权限执行任意指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c20b76e1-52c1-49a7-841c-0fa2b078fe77
