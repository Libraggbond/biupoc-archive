---
title: 润申信息企业标准化管理系统 /UpdataLogHandler.ashx SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 润申信息企业标准化管理系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GI5Doz_7X1OXqrP1WsV9oSRC2XwoQcQs-yYbZWjGOccr86xGY7NBJ2QnxjxqugAQixZDZDLlpwEZ-fDUWSHx1Py3a4JIPjj6n9z9sg4hwReoZove5PN6X-DbDeP1RFaRluWv_GSmvXg66Q
references:
- https://cn-sec.com/archives/2803428.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.ddpoc.com/DVB-2024-7491.html
- https://security.zone.ci/vulns/msec/307845.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
---

# 润申信息企业标准化管理系统 /UpdataLogHandler.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GI5Doz_7X1OXqrP1WsV9oSRC2XwoQcQs-yYbZWjGOccr86xGY7NBJ2QnxjxqugAQixZDZDLlpwEZ-fDUWSHx1Py3a4JIPjj6n9z9sg4hwReoZove5PN6X-DbDeP1RFaRluWv_GSmvXg66Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：润申信息企业标准化管理系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

润申信息科技企业标准化管理系统通过给客户提供各种灵活的标准法规信息化管理解决方案，帮助他们实现了高效的标准法规管理，完成个性化标准法规库的信息化建设。润申信息科技企业标准化管理系统 UpdataLogHandler.ashx 接口处存在SQL注入漏洞。攻击者可利用漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2803428.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.ddpoc.com/DVB-2024-7491.html
- https://security.zone.ci/vulns/msec/307845.html
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
