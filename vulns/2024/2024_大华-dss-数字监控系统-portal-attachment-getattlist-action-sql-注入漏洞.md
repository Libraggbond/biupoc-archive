---
title: 大华 DSS 数字监控系统 /portal/attachment_getAttList.action SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华DSS数字监控系统
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YVadSIymA48HV9y9XmQCNt57X5oLaB30JWd2a42pkJ2kZhFY4UFYAbekDJb_5TGS4Nk7d3P0dvgFr_W9wy2X5dGFw4Iw5FjXKoGhXPxGg2reUD0Ig0QHq4_gfc7XVRmLimAQOln-t8dwiSmsClY
references:
- https://cn-sec.com/archives/2478274.html
- https://cn-sec.com/archives/2482340.html
- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://blog.csdn.net/qq_40550150/article/details/137189117
- https://avd.aliyun.com/detail?id=AVD-2021-910553
---

# 大华 DSS 数字监控系统 /portal/attachment_getAttList.action SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YVadSIymA48HV9y9XmQCNt57X5oLaB30JWd2a42pkJ2kZhFY4UFYAbekDJb_5TGS4Nk7d3P0dvgFr_W9wy2X5dGFw4Iw5FjXKoGhXPxGg2reUD0Ig0QHq4_gfc7XVRmLimAQOln-t8dwiSmsClY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华DSS数字监控系统
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

大华&nbsp;DSS&nbsp;数字监控系统是大华开发的一款安防视频监控系统，拥有实时监视、云台操作、录像回放、报警处理、设备管理等功能大华 DSS存在SQL注入漏洞，攻击者 /portal/attachment_getAttList.action 路由发送特殊构造的数据包，利用报错注入获取数据库敏感信息。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2478274.html
- https://cn-sec.com/archives/2482340.html
- https://blog.csdn.net/qq_36618918/article/details/135123380
- https://blog.csdn.net/qq_40550150/article/details/137189117
- https://avd.aliyun.com/detail?id=AVD-2021-910553
