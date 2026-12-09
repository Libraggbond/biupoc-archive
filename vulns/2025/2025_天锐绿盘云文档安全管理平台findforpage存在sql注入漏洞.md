---
title: 天锐绿盘云文档安全管理平台findForPage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 天锐绿盾
product: 天锐绿盘云文档安全管理平台
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JKjyKgweRKGu9cV0jF5Tyis5Kkulj797edsPmJQVuIHUKWhdTZ7d7l1mrQvoTAxqlkdQWlmaqcjQLwMRlYARooZpXssckotgiIcEkVMmAay_UNYuBExMXg4zqhMq7EaVJdk
references:
- https://ddpoc.com/DVB-2025-9886.html
- https://cn-sec.com/archives/5050919.html
- https://github.com/leyiang12138/-POC-/tree/main/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0findForPage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/5
---

# 天锐绿盘云文档安全管理平台findForPage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JKjyKgweRKGu9cV0jF5Tyis5Kkulj797edsPmJQVuIHUKWhdTZ7d7l1mrQvoTAxqlkdQWlmaqcjQLwMRlYARooZpXssckotgiIcEkVMmAay_UNYuBExMXg4zqhMq7EaVJdk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天锐绿盘云文档安全管理平台
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档安全管理平台中的 findForPage接口存在SQL注入漏洞，该漏洞允许攻击者通过构造恶意的SQL查询参数，直接操控数据库查询语句，从而获取未授权的数据、修改数据库内容或执行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9886.html
- https://cn-sec.com/archives/5050919.html
- https://github.com/leyiang12138/-POC-/tree/main/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%98%E4%BA%91%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0findForPage%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/5
