---
title: 微商城系统 /api/api.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024
vendor: ''
product: 微商城系统
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q7KH12ai-vMa6f0s6-2K-M_wDtgBsKzPNyedn8au1aYgAocW7SLh7yl_kBQeX6EPq1TyOAJgTh4G9-Wkn6-zJpH3qO08D2bM
references: []
---

# 微商城系统 /api/api.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q7KH12ai-vMa6f0s6-2K-M_wDtgBsKzPNyedn8au1aYgAocW7SLh7yl_kBQeX6EPq1TyOAJgTh4G9-Wkn6-zJpH3qO08D2bM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024
- **影响产品**：微商城系统
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

微商城系统，又称微信商城系统，是基于微信等社交平台构建的一种小型电子商务系统。该系统融合了社交媒体的互动性和网络商城的交易功能，为商家提供了一个集商品展示、在线交易、营销推广、用户管理、数据分析等功能于一体的综合性电商平台。系统充分利用了微信的社交属性和广泛的用户基础，通过微信公众号或小程序等形式，为商家搭建起一个便捷的在线商城。用户无需下载额外应用，即可在微信内完成商品的浏览、选购、支付等操作，享受全方位的购物体验。微商城系统 apl.php 接口处存在任意文件上传漏洞，未经身份验证的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
