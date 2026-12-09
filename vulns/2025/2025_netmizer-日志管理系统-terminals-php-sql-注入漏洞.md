---
title: NetMizer 日志管理系统 /terminals.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,AI
vendor: ''
product: NetMizer日志管理系统
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lliAVmTEL62DpbQyHmBJfyt9ufgWzceP3TNSS12ilKvbPnt3MyN-zjIm0mR0rDZIG-1BOQqJpyxGCZYSm_7n9zhRgGJ8mnRN1DGzZDpwuZspQjRgHOA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://wiki.shikangsi.com/post/5924/
- https://www.tutusec.com/author/3/page/14?orderby=modified&tab=post
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# NetMizer 日志管理系统 /terminals.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lliAVmTEL62DpbQyHmBJfyt9ufgWzceP3TNSS12ilKvbPnt3MyN-zjIm0mR0rDZIG-1BOQqJpyxGCZYSm_7n9zhRgGJ8mnRN1DGzZDpwuZspQjRgHOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,AI
- **影响产品**：NetMizer日志管理系统
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

NetMizer日志管理系统存在SQL注入漏洞，攻击者可以通过向{{{backquote}}}terminals.php{{{backquote}}}接口发送特制的SQL语句，获取数据库中的敏感信息，例如数据库用户等，可能导致数据泄露和系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/NetMizer/NetMizer%E6%97%A5%E5%BF%97%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fterminals%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://mrxn.net/jswz/netmizer-data-echart-terminals-device-sqli.html
- https://wiki.shikangsi.com/post/5924/
- https://www.tutusec.com/author/3/page/14?orderby=modified&tab=post
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
