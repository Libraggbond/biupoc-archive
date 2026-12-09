---
title: Crawlab /users 任意管理用户创建漏洞
cve: ''
severity: 高危
type: 任意用户注册
vendor: ''
product: Crawlab
published: '2022-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WC1NBpUV5Bv7mj4v3z-OBALmWhTYr1AhiI5mLEc3IERly-ISIEGm01P-P4hyLGA_cRtqsXtdd6l7J87QbwRoTjN7ZEHJFk2E
references:
- https://www.ddpoc.com/DVB-2022-3472.html
---

# Crawlab /users 任意管理用户创建漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WC1NBpUV5Bv7mj4v3z-OBALmWhTYr1AhiI5mLEc3IERly-ISIEGm01P-P4hyLGA_cRtqsXtdd6l7J87QbwRoTjN7ZEHJFk2E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意用户注册
- **影响产品**：Crawlab
- **收录日期**：2022-03-09
- **PoC 状态**：Not yet public

## 描述

Crawlab 后台 /api/users接口存在未授权访问，控制者可通过该接口创建任意账户获取后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3472.html
