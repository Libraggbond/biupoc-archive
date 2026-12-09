---
title: iGenus邮件系统-任意代码执行
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: iGENUS邮件系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sLwgITtdHjF9rP27oI8r92kCRUqeN8ICf4Pw4uKu8h6-O8DxQc0YEPVGjoXc84AVOocTJ0ynUEkdlKZOBdaZbw
references:
- https://www.ddpoc.com/DVB-2021-1122.html
---

# iGenus邮件系统-任意代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sLwgITtdHjF9rP27oI8r92kCRUqeN8ICf4Pw4uKu8h6-O8DxQc0YEPVGjoXc84AVOocTJ0ynUEkdlKZOBdaZbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：iGENUS邮件系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】IGenus邮件系统 【漏洞描述】该系统/home/webmail/igenus/include/login_inc.php文件存在任意代码执行漏洞，无需登录，可直接getshell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1122.html
