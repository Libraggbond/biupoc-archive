---
title: 用友U8Cloud系统接口 MeasureQResultAction存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BRvd_8GdU6tPX0sSD9WU8CDNO0MQyPx_2hQQ4TMn9sM_00ChI11UuptnL8UBS4fpJhlFj84eHoehNrmDnYKZuyT5aNsoDKSYKrH4NFyAjcwvaZu4KpJ3EOc9BhCLuA
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8066.html
- https://www.secevery.com/toBugInfo?id=1827952536942977026
---

# 用友U8Cloud系统接口 MeasureQResultAction存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BRvd_8GdU6tPX0sSD9WU8CDNO0MQyPx_2hQQ4TMn9sM_00ChI11UuptnL8UBS4fpJhlFj84eHoehNrmDnYKZuyT5aNsoDKSYKrH4NFyAjcwvaZu4KpJ3EOc9BhCLuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-08-25
- **PoC 状态**：Not yet public

## 描述

U8cloud是用友针对企业级市场推出的云ERP整体解决方案，它全面支持集团管理、异地经营，集采集销多组织业务协同、多工厂制造、人力资源集团管理与服务、客户O2O商业创新。用友U8Cloud nc.ui.iufo.query.measurequery.MeasureQResultAction接口处存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8066.html
- https://www.secevery.com/toBugInfo?id=1827952536942977026
