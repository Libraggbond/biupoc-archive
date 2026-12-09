---
title: 泛微e-office attendance.wsdl.php sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Office
published: '2025-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LXLs4ggl2T8xkfVLoo1MyGT9D3L2Xn5NB6wQEVAn3YUUBJPDjM4w584sYKl5RVmAwF4OQTyjfygXpk1q15taBO6eQLlrdMWTypxf_ms
references:
- https://mrxn.net/jswz/eoffice-webservice-json-attendance-attendance-wsdl-SaveAttendance-sqli.html
- https://www.ddpoc.com/DVB-2025-8951.html
- https://mrxn.net/jswz/eoffice-webservice-json-notify-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
---

# 泛微e-office attendance.wsdl.php sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LXLs4ggl2T8xkfVLoo1MyGT9D3L2Xn5NB6wQEVAn3YUUBJPDjM4w584sYKl5RVmAwF4OQTyjfygXpk1q15taBO6eQLlrdMWTypxf_ms) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Office
- **收录日期**：2025-03-11
- **PoC 状态**：Not yet public

## 描述

泛微e-office attendance.wsdl.php 接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-webservice-json-attendance-attendance-wsdl-SaveAttendance-sqli.html
- https://www.ddpoc.com/DVB-2025-8951.html
- https://mrxn.net/jswz/eoffice-webservice-json-notify-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
