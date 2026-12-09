---
title: 用友时空 KSOA servlet/imagefield 文件 sKeyvalue 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友时空
published: '2023-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d6lLuMPhnJPZH8X1laFx7N0KEThZ1xAS0P_Q8hZXu8wvSRztV7vkdA0FHv4QSJ9kVRKmZgNkyiPX_nFDpS_au4XuMflnVTvmGYOyU8nIGgPOp0Eltd1O5o1cq1et3I2HwI7sOY48EME
references:
- https://gobysec.net/updates#UFIDA
---

# 用友时空 KSOA servlet/imagefield 文件 sKeyvalue 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d6lLuMPhnJPZH8X1laFx7N0KEThZ1xAS0P_Q8hZXu8wvSRztV7vkdA0FHv4QSJ9kVRKmZgNkyiPX_nFDpS_au4XuMflnVTvmGYOyU8nIGgPOp0Eltd1O5o1cq1et3I2HwI7sOY48EME) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友时空
- **收录日期**：2023-08-10
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的IT需求推出的统一的 IT 基础架构，它可以让流通企业各个时期建立的IT系统之间彼此轻松对话，帮助流通企业保护原有的 IT 投资，简化 IT 管理，提升竞争能力，确保企业整体的战略目标以及创新活动的实现。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#UFIDA
