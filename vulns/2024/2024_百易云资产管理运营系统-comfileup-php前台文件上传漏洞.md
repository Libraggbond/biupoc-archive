---
title: 百易云资产管理运营系统 comfileup.php前台文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 百易
product: 百易云资产管理运营系统
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BWSh_drEdUbgsmTrku4wDk_GOwPWnNN5yI0Cf80GBDnAW6OYhp0JQRr8wcirXDI1xdEhbVu-xiaoUw-rrAuG6AN4J8T-iZduIMW6L72df45ijtRWgRkr5LqLo359JCIwrnk
references:
- https://www.ddpoc.com/DVB-2024-7673.html
---

# 百易云资产管理运营系统 comfileup.php前台文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BWSh_drEdUbgsmTrku4wDk_GOwPWnNN5yI0Cf80GBDnAW6OYhp0JQRr8wcirXDI1xdEhbVu-xiaoUw-rrAuG6AN4J8T-iZduIMW6L72df45ijtRWgRkr5LqLo359JCIwrnk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

百易云资产管理运营系统 comfileup.php 接口存在文件上传漏洞，未经身份验证的攻击者通过漏洞上传恶意后门文件，执行任意代码，从而获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7673.html
