---
title: 用友U8CRM /import 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,命令执行,HW-2024
vendor: 用友
product: 用友U8CRM
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hRPad2w6AQbiakYyOL5vrHMBQ5vXWbfrZiu-CPPfA4A-xoYMzLg33UzTbSEvdunUWfb8e1BFKcWEbRWlGuN52YQ
references:
- https://gobysec.net/updates#Yonyou
---

# 用友U8CRM /import 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hRPad2w6AQbiakYyOL5vrHMBQ5vXWbfrZiu-CPPfA4A-xoYMzLg33UzTbSEvdunUWfb8e1BFKcWEbRWlGuN52YQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,命令执行,HW-2024
- **影响产品**：用友U8CRM
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

用友CRM系统客户关系管理的第一需求就是对客户资源的集中管理，即为客户资源的企业化管理,可以避免因业务调整或人员变动造成的客户资源流失和客户管理盲区的产生;更重要是可以基于客户状况来归集相关业务信息，通过完善的信息来支持业务角色的工作,同时达到对业务阶段和行动的监控指导。这也是CRM对企业带来的核心变化。其接口import.php存在任意文件上传漏洞，攻击者课通过该漏洞获取系统服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
