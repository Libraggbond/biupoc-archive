---
title: bootplus download接口存在任意文件下载
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: bootplus
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uvVUZYriwObd16d7VsB_5RC5pbY5a9rZFAq4kO4ZKHkIsm5xbssnNDhBhVVoqgNT5b6RLfUcZw2TrbjO-iTT5sTwrYJLfXgMUwY
references:
- https://www.ddpoc.com/DVB-2025-8819.html
- https://cn-sec.com/archives/3690894.html
- https://blog.csdn.net/gitblog_01085/article/details/147817166
- https://blog.csdn.net/shelter1234567/article/details/145640497
- https://blog.csdn.net/shelter1234567/category_12889570.html
---

# bootplus download接口存在任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uvVUZYriwObd16d7VsB_5RC5pbY5a9rZFAq4kO4ZKHkIsm5xbssnNDhBhVVoqgNT5b6RLfUcZw2TrbjO-iTT5sTwrYJLfXgMUwY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：bootplus
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

bootplus是基于SpringBoot + Shiro +MyBatisPlus的权限管理框架，该系统拥有接口管理，权限管理，监控组件等功能的一体化权限管理框架.其中download接口存在任意文件下载,攻击者可以有效对系统文件进行读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8819.html
- https://cn-sec.com/archives/3690894.html
- https://blog.csdn.net/gitblog_01085/article/details/147817166
- https://blog.csdn.net/shelter1234567/article/details/145640497
- https://blog.csdn.net/shelter1234567/category_12889570.html
