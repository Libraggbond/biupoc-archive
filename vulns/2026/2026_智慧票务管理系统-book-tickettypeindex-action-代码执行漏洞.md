---
title: 智慧票务管理系统 /book/tickettypeindex.action 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 智慧票务管理系统
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fTk7laNHer6imnKYgQR41-1KzpWLinQ6DE3guv2f2TWhROUH6ll1-4moqNESIOlLvYKlKB4Fj2bChL4O-_BubCP9iJUOr1Or-gNEsR48ix3o5mIMRkKM-VlbnCtxgptnzJFn
references:
- https://gobysec.net/updates#
---

# 智慧票务管理系统 /book/tickettypeindex.action 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fTk7laNHer6imnKYgQR41-1KzpWLinQ6DE3guv2f2TWhROUH6ll1-4moqNESIOlLvYKlKB4Fj2bChL4O-_BubCP9iJUOr1Or-gNEsR48ix3o5mIMRkKM-VlbnCtxgptnzJFn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：智慧票务管理系统
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

深圳市鼎游信息技术有限公司智慧票务管理系统是一款专业的旅游景区票务管理软件，提供门票预订、检票验票、票务统计、财务管理等功能，广泛应用于景区、乐园、场馆等旅游娱乐场所。智慧票务管理系统 /book/tickettypeindex.action 接口存在Struts2 OGNL注入漏洞，攻击者可通过redirect参数执行任意Java代码和系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
