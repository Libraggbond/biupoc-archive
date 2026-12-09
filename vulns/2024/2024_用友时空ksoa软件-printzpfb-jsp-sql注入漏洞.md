---
title: 用友时空KSOA软件 PrintZPFB.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2024-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DZI-kmGX2DHIWdcT7kMG0lCrZzRfknSHz4sv3E3iYL18NXQ1p4Nt5I19XY1bZVOXItMCKukscYbQ2MB2GUCazoxz5D75eBbQDJIcPAQiYQ
references:
- https://stack.chaitin.com/vuldb/detail/8686b8e1-ab4b-4752-bc96-f0e0bccc9d64
---

# 用友时空KSOA软件 PrintZPFB.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DZI-kmGX2DHIWdcT7kMG0lCrZzRfknSHz4sv3E3iYL18NXQ1p4Nt5I19XY1bZVOXItMCKukscYbQ2MB2GUCazoxz5D75eBbQDJIcPAQiYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2024-07-29
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA存在SQL注入漏洞。该漏洞出现在 /kp/PrintZPFB.jsp 路径中，攻击者可以通过在注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8686b8e1-ab4b-4752-bc96-f0e0bccc9d64
