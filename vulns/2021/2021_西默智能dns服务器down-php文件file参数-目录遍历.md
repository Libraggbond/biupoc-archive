---
title: 西默智能DNS服务器down.php文件file参数-目录遍历
cve: ''
severity: 低危
type: 目录遍历
vendor: ''
product: DNS服务器
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IUcPFOnK-rlaDjjunI0IqQQMznnTE5v8faMMH8SeOThL7HZm1UK1E6DJ5XQK5oGHqKda0lv7047-29wRfSHEFnWMrNBy6znYi_ZVLQRUeP1-BOS1CpJyYA
references:
- https://www.ddpoc.com/DVB-2021-744.html
---

# 西默智能DNS服务器down.php文件file参数-目录遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IUcPFOnK-rlaDjjunI0IqQQMznnTE5v8faMMH8SeOThL7HZm1UK1E6DJ5XQK5oGHqKda0lv7047-29wRfSHEFnWMrNBy6znYi_ZVLQRUeP1-BOS1CpJyYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：目录遍历
- **影响产品**：DNS服务器
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】西默智能DNS服务器 【漏洞描述】西默智能DNS服务器/js/log/down.php文件的file参数存在目录遍历漏洞会导致任意文件读取、泄露系统配置文件、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-744.html
