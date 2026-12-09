---
title: 微商城系统 /goods.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: ''
product: 微商城系统
published: '2024-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9Ub-Mjhd5zZ6yhMo9JBiIF3h_drMQTEEsG05DH3ypYmY41QOp7YgPc9MR7jAj-6azq22lw8NYG5TYzP8nczubj9QKYuOag
references: []
---

# 微商城系统 /goods.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9Ub-Mjhd5zZ6yhMo9JBiIF3h_drMQTEEsG05DH3ypYmY41QOp7YgPc9MR7jAj-6azq22lw8NYG5TYzP8nczubj9QKYuOag) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：微商城系统
- **收录日期**：2024-08-21
- **PoC 状态**：Not yet public

## 描述

微商城系统，又称微信商城系统，是基于微信等社交平台构建的一种小型电子商务系统。该系统融合了社交媒体的互动性和网络商城的交易功能，为商家提供了一个集商品展示、在线交易、营销推广、用户管理、数据分析等功能于一体的综合性电商平台。系统充分利用了微信的社交属性和广泛的用户基础，通过微信公众号或小程序等形式，为商家搭建起一个便捷的在线商城。用户无需下载额外应用，即可在微信内完成商品的浏览、选购、支付等操作，享受全方位的购物体验。微商城系统 goods.php 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
