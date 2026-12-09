---
title: 用友分析云 /druid 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apache
product: 用友分析云
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZBFA77Yj8yfg_amTQBc1PKsafYaJjLgJ_UYcpavIh1_Lipd09WdOt-ArCTDggHzeJ7nWzsMfOgB__C8G86qSKM-zEfBbsGk
references:
- https://blog.csdn.net/qq_34780861/article/details/137281645
- https://cn-sec.com/archives/2852105.html
- https://www.ddpoc.com/DVB-2023-5785.html
- https://cn-sec.com/archives/3096422.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/qq_50854662/article/details/130677150
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://github.com/byXewl/book/blob/master/druid%E6%9C%AA%E6%8E%88%E6%9D%83%E6%BC%8F%E6%B4%9E.md
---

# 用友分析云 /druid 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZBFA77Yj8yfg_amTQBc1PKsafYaJjLgJ_UYcpavIh1_Lipd09WdOt-ArCTDggHzeJ7nWzsMfOgB__C8G86qSKM-zEfBbsGk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：用友分析云
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

用友分析云存在druid未授权访问漏洞，用友分析云默认启动druid，未对druid做登录认证，导致任意用户可直接访问druid，读取session、数据库配置、SQL监控、Spring监控、查看JsonApi。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_34780861/article/details/137281645
- https://cn-sec.com/archives/2852105.html
- https://www.ddpoc.com/DVB-2023-5785.html
- https://cn-sec.com/archives/3096422.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/qq_50854662/article/details/130677150
- https://zhuanlan.zhihu.com/p/673523895
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://github.com/byXewl/book/blob/master/druid%E6%9C%AA%E6%8E%88%E6%9D%83%E6%BC%8F%E6%B4%9E.md
