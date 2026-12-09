---
title: FEBS 后台权限管理系统 Shiro 反序列化漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: apache
product: Shiro
published: '2024-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N6hEny7iv4qGBo-JE9KTBaRi4UM8WRbH4DZPbeiyhEAzdZaZ4S8wcRdPI_wddN3kKH3YzwSmViXH-hUNjsaTZ9TyR-5gyuWoXYuYFzu6EVcQ
references:
- https://www.ddpoc.com/DVB-2024-6306.html
---

# FEBS 后台权限管理系统 Shiro 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N6hEny7iv4qGBo-JE9KTBaRi4UM8WRbH4DZPbeiyhEAzdZaZ4S8wcRdPI_wddN3kKH3YzwSmViXH-hUNjsaTZ9TyR-5gyuWoXYuYFzu6EVcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Shiro
- **收录日期**：2024-02-28
- **PoC 状态**：Not yet public

## 描述

FEBS 是一个简单高效的后台权限管理系统。项目基础框架采用全新的Java Web开发框架 —— SpringBoot2.0.4，消除了繁杂的XML配置，使得二次开发更为简单；数据访问层采用Mybatis，同时引入了通用Mapper和PageHelper插件，可快速高效的对单表进行增删改查操作，消除了大量传统XML配置SQL的代码；安全框架采用时下流行的ApacheShiro，可实现对按钮级别的权限控制；前端页面使用Bootstrap构建，主题风格为时下Google最新设计语言MaterialDesign，并提供多套配色以供选择。FEBS意指：Fast，Easy use，Beautiful和Safe。FEBS&nbsp;存在 shiro反序列化漏洞，该漏洞源于软件存在硬编码的 shiro-key，攻击者可利用该 key生成恶意的序列化数据，在服务器上执行任意代码，执行系统命令、或打入内存马等，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6306.html
