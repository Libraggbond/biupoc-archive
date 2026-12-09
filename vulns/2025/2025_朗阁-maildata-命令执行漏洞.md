---
title: 朗阁 maildata 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: maildata
published: '2025-07-10 14:40:35'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PJhk6sIvAkxhyp42r6iGL9YUb4-hiabEG_QJbuTQb05NZ6CXMCESD-UUjcKraBO2pe02aaNbbtiUnqFtqg
references:
- https://www.secrss.com/articles/81659
- https://www.maildata.cn/
- https://zhuanlan.zhihu.com/p/234429926
- https://github.com/crushforyou/2025hvv-poc/tree/main/Maildata
- https://www.secrss.com/articles?tag=%E9%82%AE%E4%BB%B6%E5%AE%89%E5%85%A8
- https://www.maildata.cn/sys-nd/54.html
---

# 朗阁 maildata 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PJhk6sIvAkxhyp42r6iGL9YUb4-hiabEG_QJbuTQb05NZ6CXMCESD-UUjcKraBO2pe02aaNbbtiUnqFtqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：maildata
- **收录日期**：2025-07-10 14:40:35
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/81659
- https://www.maildata.cn/
- https://zhuanlan.zhihu.com/p/234429926
- https://github.com/crushforyou/2025hvv-poc/tree/main/Maildata
- https://www.secrss.com/articles?tag=%E9%82%AE%E4%BB%B6%E5%AE%89%E5%85%A8
- https://www.maildata.cn/sys-nd/54.html
