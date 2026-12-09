---
title: 宝塔面板phpMyAdmin未授权访问漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 宝塔面板
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LvBX2TAGO9fVgIAZ5UyvSDVb4TMZ51Clg3gqhMIuKdL9NMh3ccCep5gg6HjUXoxhRbkR4eUdE-TP8BSuWIwV2Zk50wfBVw
references:
- https://www.ddpoc.com/DVB-2021-2101.html
---

# 宝塔面板phpMyAdmin未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LvBX2TAGO9fVgIAZ5UyvSDVb4TMZ51Clg3gqhMIuKdL9NMh3ccCep5gg6HjUXoxhRbkR4eUdE-TP8BSuWIwV2Zk50wfBVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：宝塔面板
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

宝塔面板在部署phpmyadmin时，直接部署在http://ip:888/pma/路径下，且不需要验证用户名密码直接访问，对数据库安全构成严重威胁，攻击者甚至可以通过数据库获得服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2101.html
