---
title: GitStack可视化应用的user页面-用户信息泄漏
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: GitStack
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GcMgcI389uENyC9tO_D_siVqP4o1TV3izQCip_9omKJPGdkUhHIenkQlesdDSnOebR6B-KWPAK8t31Dw6lsZnzGDQx1rO3eFBLKhDnfc51bj-A
references:
- https://www.ddpoc.com/DVB-2021-255.html
---

# GitStack可视化应用的user页面-用户信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GcMgcI389uENyC9tO_D_siVqP4o1TV3izQCip_9omKJPGdkUhHIenkQlesdDSnOebR6B-KWPAK8t31Dw6lsZnzGDQx1rO3eFBLKhDnfc51bj-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：GitStack
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】GitStack 【涉及版本】2.3.10 【漏洞描述】 GitStack是一款在Windows下搭建非常方便的Git服务器，GitStack内部采用Apache HTTPserver作为服务器，使用http协议对Git进行封装，整合的已经比较完备。GitStack安装配置简单，非常好用。GitStack的2.3.10版本的user页面在未授权的情况下直接访问会泄露用户的用户名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-255.html
