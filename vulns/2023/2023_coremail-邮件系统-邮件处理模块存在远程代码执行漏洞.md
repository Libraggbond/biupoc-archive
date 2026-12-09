---
title: Coremail 邮件系统 邮件处理模块存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Coremail
published: '2023-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZVAkBZo30c_cg9x-9id5mVOlRYgnGmU7GywI-iIy7Xx-0ShXQKBq54d96wJmlYR5-mCc9h2lBIsA_lsYCEGuGcsMlTXLkyzikv9-X_sq7aULm6PWAnNEhbUA9iOSxw
references:
- https://zhi.oscs1024.com/4901.html
- https://blog.csdn.net/Jdjdjjdjdjdje/article/details/132431019
- https://www.lsgx.com.cn/info/tzgg_info/8899.html
- https://www.jlht168.com/post/t/RTK.html
- https://www.oscs1024.com/hd/MPS-mw17-2f3h
---

# Coremail 邮件系统 邮件处理模块存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZVAkBZo30c_cg9x-9id5mVOlRYgnGmU7GywI-iIy7Xx-0ShXQKBq54d96wJmlYR5-mCc9h2lBIsA_lsYCEGuGcsMlTXLkyzikv9-X_sq7aULm6PWAnNEhbUA9iOSxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Coremail
- **收录日期**：2023-08-21
- **PoC 状态**：Not yet public

## 描述

Coremail 邮件处理模块 存在远程代码执行漏洞 ，只需向任意邮箱发送一封邮件，即可导致Coremail的服务端执行任意代码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhi.oscs1024.com/4901.html
- https://blog.csdn.net/Jdjdjjdjdjdje/article/details/132431019
- https://www.lsgx.com.cn/info/tzgg_info/8899.html
- https://www.jlht168.com/post/t/RTK.html
- https://www.oscs1024.com/hd/MPS-mw17-2f3h
