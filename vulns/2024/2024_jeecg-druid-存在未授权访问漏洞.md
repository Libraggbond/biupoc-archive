---
title: jeecg druid 存在未授权访问漏洞
cve: ''
severity: 中危
type: 信息泄漏,认证绕过/未认证
vendor: apache
product: Jeecg
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v1LFEpsYwCQTV-Nxl2WXXUFVe1I7tRREtd4vp1wAPSdgUnWmGt6xIV3_jNlvXvO3ORUrgnYJF1pWR82zHp9yQIUm
references:
- https://www.ddpoc.com/DVB-2024-7674.html
---

# jeecg druid 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v1LFEpsYwCQTV-Nxl2WXXUFVe1I7tRREtd4vp1wAPSdgUnWmGt6xIV3_jNlvXvO3ORUrgnYJF1pWR82zHp9yQIUm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏,认证绕过/未认证
- **影响产品**：Jeecg
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

JEECG(J2EE Code Generation) 是开源的代码生成平台，目前官方已停止维护。接口存在未授权访问，可以获取用户cookie信息进行登录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7674.html
