---
title: Cyberwisdom wizBank 学习管理平台 /user/checkUserName 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Cyberwisdom wizBank
published: '2023-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yOQXMC2pKwUUh3wsywS1cpTSH_YmJiOGOLnzOz9Xsby3TVOfMp8JjTIFb7N-UGz8a6MQNN70LXdPDJ0Cmltt12iGP9JI3CgsORNjI26N8qCUApGChTUaNiAULBbqTWYPyqWkufs621raR56FRchzY78
references:
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2016-0166301
- https://github.com/Lucifer1993/AngelSword/blob/master/pocdb.py
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-087297
---

# Cyberwisdom wizBank 学习管理平台 /user/checkUserName 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yOQXMC2pKwUUh3wsywS1cpTSH_YmJiOGOLnzOz9Xsby3TVOfMp8JjTIFb7N-UGz8a6MQNN70LXdPDJ0Cmltt12iGP9JI3CgsORNjI26N8qCUApGChTUaNiAULBbqTWYPyqWkufs621raR56FRchzY78) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Cyberwisdom wizBank
- **收录日期**：2023-03-21
- **PoC 状态**：Not yet public

## 描述

Cyberwisdom的wizBank学习管理平台的6.0和6.1版本/app/user/checkUserName文件存在SQL注入漏洞，登录页面参数usr_ste_usr_id未进行过滤，可获取敏感数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2016-0166301
- https://github.com/Lucifer1993/AngelSword/blob/master/pocdb.py
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-087297
