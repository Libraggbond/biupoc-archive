---
title: 海康威视 NCG 联网网关 login.php 文件目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 海康威视
product: 海康威视NCG联网网关
published: '2023-05-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sVJz6067q0QDBpouTpqcIE_yJa9YV0EEgBOaH-jQ0cPIC7KpaezahYYZrlYbRzrA9IxPub2Qnj_nhsC6GYYOoxiFIu2JJoXDutNI2MAhvqxtkj3YO4wf6XaFlA
references:
- https://gobysec.net/updates#Hikvision
---

# 海康威视 NCG 联网网关 login.php 文件目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sVJz6067q0QDBpouTpqcIE_yJa9YV0EEgBOaH-jQ0cPIC7KpaezahYYZrlYbRzrA9IxPub2Qnj_nhsC6GYYOoxiFIu2JJoXDutNI2MAhvqxtkj3YO4wf6XaFlA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：海康威视NCG联网网关
- **收录日期**：2023-05-19
- **PoC 状态**：Not yet public

## 描述

海康威视 NCG 联网网关是一款集信令网关服务、媒体网关服务、安全认证、权限管理、日志管理以及网管功能于一体的电信级联网网关设备。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Hikvision
