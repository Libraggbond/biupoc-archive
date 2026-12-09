---
title: 用友NC changeEvent 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FRrNMgf8CgqYSg6gC6xxTeUpd014ED1DY3vfVUkYnGQwAaMRjSwqzlEsc14GhQrL915Mi5XHnsDy2lXuUgTS-oKC0uRK
references:
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-changeEvent-sqli.html
- https://ddpoc.com/DVB-2025-9378.html
- https://github.com/kk12-30/2025hvv
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.tutusec.com/page/6?orderby=views
---

# 用友NC changeEvent 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FRrNMgf8CgqYSg6gC6xxTeUpd014ED1DY3vfVUkYnGQwAaMRjSwqzlEsc14GhQrL915Mi5XHnsDy2lXuUgTS-oKC0uRK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-06-16
- **PoC 状态**：Not yet public

## 描述

用友NC changeEvent 存在SQL注入漏洞，未授权的攻击者可以通过此漏洞获取数据库权限，进 ⼀步利⽤可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-changeEvent-sqli.html
- https://ddpoc.com/DVB-2025-9378.html
- https://github.com/kk12-30/2025hvv
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.tutusec.com/page/6?orderby=views
