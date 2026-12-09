---
title: 东胜物流软件WorkFlowGridSource.aspx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流管理软件
published: '2025-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zKZBlH0U1Vh-7ExcqFdDSd80743QYr6VHu8bTobX-b6TotQBlLINAJUzg4AJX-058Qi2ceXy4Kz5AThVQ71umwviLgbuNiYu6Dlgc-jVnzgihRSeMU8M7lc
references:
- https://mrxn.net/jswz/dongsheng-WorkFlowGridSource-sqli.html
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12151
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/page/16
---

# 东胜物流软件WorkFlowGridSource.aspx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zKZBlH0U1Vh-7ExcqFdDSd80743QYr6VHu8bTobX-b6TotQBlLINAJUzg4AJX-058Qi2ceXy4Kz5AThVQ71umwviLgbuNiYu6Dlgc-jVnzgihRSeMU8M7lc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流管理软件
- **收录日期**：2025-07-10
- **PoC 状态**：Not yet public

## 描述

东胜物流软件WorkFlowGridSource.aspx 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/dongsheng-WorkFlowGridSource-sqli.html
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12151
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/page/16
