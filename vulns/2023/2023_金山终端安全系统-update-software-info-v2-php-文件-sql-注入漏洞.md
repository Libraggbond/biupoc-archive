---
title: 金山终端安全系统 update_software_info_v2.php 文件 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 金山终端安全系统
published: '2023-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I7HCdN_OeGj-j5RYD9qYNnIBM2xPu9Z6LKf1TOuYVwVbuwlKpLUOP8NEVqKtZOCDWsRCZgrh1I9pFNj6O9Sq23nNQwDs8xBNUn0ARlvC2K4NSiG-Qu0j4HuW7oHoIcW87e2hU-mxiQ
references:
- https://gobysec.net/updates#Kingsoft
---

# 金山终端安全系统 update_software_info_v2.php 文件 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I7HCdN_OeGj-j5RYD9qYNnIBM2xPu9Z6LKf1TOuYVwVbuwlKpLUOP8NEVqKtZOCDWsRCZgrh1I9pFNj6O9Sq23nNQwDs8xBNUn0ARlvC2K4NSiG-Qu0j4HuW7oHoIcW87e2hU-mxiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：金山终端安全系统
- **收录日期**：2023-10-18
- **PoC 状态**：Not yet public

## 描述

金山终端安全系统是专门为政府、军工、能源、教育、医疗及集团化企业设计的终端安全管理平台。金山终端安全系统 Web 控制台存在 SQL 注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Kingsoft
