---
title: 致翔 OA /DocManage/WorkFlow/uploaddisk.aspx 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 致翔OA
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hrubjeyc781CXhl8s9FyYseT75jkjhMcYKxWDmghOD5t72teIHhYiTKVqlEFMHjg1iaF1wEKSQJelW1sheBBMdHkoIJ25YykhWK9wj0W5isaxh1_warl9sj2Hg
references:
- https://www.secevery.com/toBugInfo?id=1875141283645538305
- https://www.secevery.com/toBugInfo?id=1874771348297662466
- https://www.zhousa.com/archives/71371.html
- https://wiki.shikangsi.com/profile/440/?page=7
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 致翔 OA /DocManage/WorkFlow/uploaddisk.aspx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hrubjeyc781CXhl8s9FyYseT75jkjhMcYKxWDmghOD5t72teIHhYiTKVqlEFMHjg1iaF1wEKSQJelW1sheBBMdHkoIJ25YykhWK9wj0W5isaxh1_warl9sj2Hg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：致翔OA
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

致翔 OA 系统在 /DocManage/WorkFlow/uploaddisk.aspx 页面存在文件上传漏洞，攻击者可以通过上传特制的 ASPX 文件，执行恶意代码，从而实现远程代码执行，可能导致敏感信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1875141283645538305
- https://www.secevery.com/toBugInfo?id=1874771348297662466
- https://www.zhousa.com/archives/71371.html
- https://wiki.shikangsi.com/profile/440/?page=7
- https://zhuanlan.zhihu.com/p/1932214870562047555
