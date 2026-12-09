---
title: 美特CRM upload.jsp 存在任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 美特
product: 美特CRM
published: '2024-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DqaujYavYDt7U6XfpjvwA1ft-0-l21_8J3JAG0kEJuIgynmVXDW1QdQRkWSdDi-gjjwy6f4FG6LNBcjDK9yZ1YHW7E1ydSNhbV9rEIt6
references:
- https://www.ddpoc.com/DVB-2024-7039.html
---

# 美特CRM upload.jsp 存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DqaujYavYDt7U6XfpjvwA1ft-0-l21_8J3JAG0kEJuIgynmVXDW1QdQRkWSdDi-gjjwy6f4FG6LNBcjDK9yZ1YHW7E1ydSNhbV9rEIt6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：美特CRM
- **收录日期**：2024-05-06
- **PoC 状态**：Not yet public

## 描述

美特CRM upload.jsp接口存在文件上传漏洞，未经身份验证的远程攻击者可利用此漏洞上传恶意后门文件，执行任意指令，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7039.html
