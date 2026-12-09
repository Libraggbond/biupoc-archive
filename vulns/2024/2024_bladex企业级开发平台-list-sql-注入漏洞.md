---
title: BladeX企业级开发平台 /list SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: BladeX企业级开发平台
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6T5-CcHincqdoLYSMX456LQHOOP7UVbcyH6gopglOVp5IHxw_8jWP_aN0pd4GbWWbUbXhdVlZqCZ9ootMawFHYLdc8ClUMf00IYHY4g
references: []
---

# BladeX企业级开发平台 /list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6T5-CcHincqdoLYSMX456LQHOOP7UVbcyH6gopglOVp5IHxw_8jWP_aN0pd4GbWWbUbXhdVlZqCZ9ootMawFHYLdc8ClUMf00IYHY4g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：BladeX企业级开发平台
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

BladeX是一款精心设计的微服务架构，提供SpringCloud全套解决方案，开源中国首批完美集成 SpringCloud Alibaba 系列组件的微服务架构，基于稳定生产的商业项目升级优化而来，更加贴近企业级的需求，追求企业开发更加高效。BladeX企业级开发平台&nbsp;/api/blade-system/dict-biz/list 路径存在SQL注入漏洞，攻击者除了可以利用&nbsp;SQL&nbsp;注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
