---
title: BladeX jwt 硬编码
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: BladeX
published: '2023-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q-JOPjEOSygh6Di30qTHbA5VIoslnxCG5jwjvY9ZOHClnG5eU5YBHvgvk5pY
references:
- https://www.ddpoc.com/DVB-2023-4967.html
---

# BladeX jwt 硬编码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q-JOPjEOSygh6Di30qTHbA5VIoslnxCG5jwjvY9ZOHClnG5eU5YBHvgvk5pY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：BladeX
- **收录日期**：2023-08-17
- **PoC 状态**：Not yet public

## 描述

BladeX是一款精心设计的微服务架构，提供 SpringCloud 全套解决方案 开源中国首批完美集成 SpringCloud Alibaba系列组件的微服务架构 基于稳定生产的商业项目升级优化而来，更加贴近企业级的需求 追求企业开发更加高效，部署更加方便，生产更加稳定.该平台存在JWT硬编码凭证漏洞，攻击者可以获得后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4967.html
